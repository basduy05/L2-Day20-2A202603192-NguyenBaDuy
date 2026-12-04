#!/usr/bin/env python3
"""
Lab Ngay 20 (Road/SVM) - Tu dong Tai nhan CVAT -> Kiem tra QC 2 -> Do IAA -> Gop 200 frame.

Chuc nang:
  1. (--download) Tu dong tai toan bo nhan CVAT for video 1.1 (.xml) tu CVAT API theo cvat_manifest.json
     luu vao cvat_export/<task_name>.xml. Hoac (--local) doc truc tiep file XML da tai tay trong cvat_export/.
  2. Kiem tra du lieu QCD-25 & QCD-27: du 10 clip x 20 frame (1280px), ten %03d, 0 frame trung lap,
     du 12 cot sources.csv + canh bao giay phep.
  3. Kiem tra loi video QCV-21..24 tren tung file XML (theo Ho ten & Ma HV):
     - QCV-21: track rong / track don le bat thuong / 2 track cung lop de khit nhau (IoU >= 0.85)
     - QCV-22: flicker thuoc tinh giua 2 frame lien nhau (vd: den do -> xanh -> do)
     - QCV-23: giat hinh ve > 10 px dot bien giua 2 frame lien nhau
     - QCV-24: thong ke vong doi track & co occluded
  4. Do dong thuan IAA tren 2 overlap clip (c01, c02):
     - F1 theo tung lop & F1 tong (IoU >= 0.5 voi bbox/polygon; khoang cach polyline <= 15 px)
     - Do lech duong vach trung binh (px) (nguong dat <= 5 px)
     - Cohen's kappa cho thuoc tinh (nguong dat >= 0.80)
     - ID switch & Flicker
     - Tu dong liet ke Top 3 diem dong thuan thap nhat -> xuat iaa_report.md
  5. Gop 10 clip (200 frame) thanh merged_dataset/merged_annotations.xml (CVAT XML 1.1)
     + bao cao tong hop merged_dataset/summary_report.md & goi y Release / Hold / Rework.
"""

from __future__ import annotations

import argparse
import csv
import getpass
import io
import itertools
import json
import math
import re
import time
import xml.etree.ElementTree as ET
import zipfile
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any

import cv2
import numpy as np
import requests

BASE_DIR = Path(__file__).resolve().parent.parent
FRAMES_DIR = BASE_DIR / "frames"
SOURCES_CSV = BASE_DIR / "sources.csv"
MANIFEST_FILE = BASE_DIR / "cvat_manifest.json"
EXPORT_DIR = BASE_DIR / "cvat_export"
MERGED_DIR = BASE_DIR / "merged_dataset"
IAA_REPORT_MD = BASE_DIR / "iaa_report.md"

REQUIRED_SOURCE_COLS = [
    "clip_id", "video_file", "source_type", "url_or_owner", "licence_or_consent",
    "recorded_date", "location", "start_time", "scene", "conditions", "overlap", "note",
]


# ============================================================================
# 1. TAI TU DONG TU CVAT API
# ============================================================================

def download_annotations_from_cvat(round_filter: int | None = None) -> None:
    if not MANIFEST_FILE.exists():
        raise FileNotFoundError(f"Khong tim thay {MANIFEST_FILE}. Hay chay cvat_auto_assign.py truoc hoac dung --local.")

    manifest = json.loads(MANIFEST_FILE.read_text(encoding="utf-8"))
    base_url = manifest["cvat_url"].rstrip("/")
    org = manifest.get("org", "")
    default_user = manifest.get("admin_username", "")

    print("\n=== DANG NHAP CVAT DE TAI NHAN ===")
    username = input(f"Username CVAT [{default_user}]: ").strip() or default_user
    password = getpass.getpass("Password CVAT: ")

    sess = requests.Session()
    sess.headers.update({"Accept": "application/vnd.cvat+json, application/json;q=0.9, */*;q=0.8"})
    r = sess.post(f"{base_url}/api/auth/login", json={"username": username, "password": password}, timeout=20)
    if r.status_code >= 400:
        raise RuntimeError(f"Dang nhap that bai ({r.status_code}): {r.text}")
    token = r.json().get("key")
    if token:
        sess.headers["Authorization"] = f"Token {token}"
    csrf = sess.cookies.get("csrftoken")
    if csrf:
        sess.headers["X-CSRFToken"] = csrf

    def params(extra: dict[str, Any] | None = None) -> dict[str, Any]:
        p = dict(extra or {})
        if org:
            p["org"] = org
        return p

    EXPORT_DIR.mkdir(parents=True, exist_ok=True)
    tasks = manifest.get("tasks", [])
    if round_filter is not None:
        tasks = [t for t in tasks if t.get("round") == round_filter]

    print(f"\n=== TAI {len(tasks)} FILE NHAN (CVAT FOR VIDEO 1.1) ===")
    for idx, t in enumerate(tasks, start=1):
        tid = t["task_id"]
        tname = t["task_name"]
        print(f"[{idx:02d}/{len(tasks):02d}] Dang xuat task {tid} ({tname})...")

        xml_bytes = _export_single_task_xml(sess, base_url, tid, params)
        out_xml = EXPORT_DIR / f"{tname}.xml"
        out_xml.write_bytes(xml_bytes)
        print(f"    [OK] Da luu {out_xml.relative_to(BASE_DIR)} ({len(xml_bytes):,} bytes)")


def _export_single_task_xml(sess: requests.Session, base_url: str, task_id: int, params_fn) -> bytes:
    fmt = "CVAT for video 1.1"
    # Thu API CVAT >= 2.13 (POST /dataset/export -> rq_id -> result_url)
    r = sess.post(
        f"{base_url}/api/tasks/{task_id}/dataset/export",
        params=params_fn({"format": fmt, "save_images": "false"}),
        timeout=30,
    )
    if r.status_code in (200, 201, 202):
        rq_id = r.json().get("rq_id")
        if rq_id:
            deadline = time.time() + 120
            while time.time() < deadline:
                st_r = sess.get(f"{base_url}/api/requests/{rq_id}", params=params_fn(), timeout=15)
                if st_r.status_code == 200:
                    data = st_r.json()
                    status = data.get("status", "").lower()
                    if status == "finished":
                        result_url = data.get("result_url")
                        dl = sess.get(result_url, timeout=60)
                        dl.raise_for_status()
                        return _extract_xml_from_zip_or_raw(dl.content)
                    if status == "failed":
                        raise RuntimeError(f"Export task {task_id} failed: {st_r.text}")
                time.sleep(1.5)
            raise TimeoutError(f"Timeout export task {task_id}")

    # Fallback API CVAT 2.x cu (GET /annotations?format=...&action=download)
    deadline = time.time() + 120
    while time.time() < deadline:
        r2 = sess.get(
            f"{base_url}/api/tasks/{task_id}/annotations",
            params=params_fn({"format": fmt}),
            timeout=30,
        )
        if r2.status_code == 201:
            dl = sess.get(
                f"{base_url}/api/tasks/{task_id}/annotations",
                params=params_fn({"format": fmt, "action": "download"}),
                timeout=60,
            )
            dl.raise_for_status()
            return _extract_xml_from_zip_or_raw(dl.content)
        if r2.status_code == 200:
            return _extract_xml_from_zip_or_raw(r2.content)
        time.sleep(1.5)
    raise RuntimeError(f"Khong the tai nhan cho task {task_id} (last status={r.status_code})")


def _extract_xml_from_zip_or_raw(content: bytes) -> bytes:
    if content[:2] == b"PK":
        with zipfile.ZipFile(io.BytesIO(content)) as zf:
            xmls = [n for n in zf.namelist() if n.lower().endswith(".xml")]
            if not xmls:
                raise RuntimeError("File zip export tu CVAT khong chua .xml")
            return zf.read(xmls[0])
    return content


# ============================================================================
# 2. KIEM TRA DATASET (QCD-25, QCD-27)
# ============================================================================

def check_dataset_qc() -> dict[str, Any]:
    issues_heavy: list[str] = []
    issues_major: list[str] = []
    issues_minor: list[str] = []
    clip_stats: list[dict[str, Any]] = []

    # Kiem sources.csv (QCD-25)
    src_rows: dict[str, dict[str, str]] = {}
    if not SOURCES_CSV.exists():
        issues_heavy.append("QCD-25: Thieu file sources.csv")
    else:
        with open(SOURCES_CSV, "r", encoding="utf-8-sig", newline="") as f:
            reader = csv.DictReader(f)
            cols = reader.fieldnames or []
            missing_cols = [c for c in REQUIRED_SOURCE_COLS if c not in cols]
            if missing_cols:
                issues_heavy.append(f"QCD-25: sources.csv thieu cot {missing_cols}")
            for row in reader:
                cid = (row.get("clip_id") or "").strip()
                if not cid:
                    continue
                src_rows[cid] = row
                lic = (row.get("licence_or_consent") or "").strip()
                if not lic or any(k in lic.upper() for k in ("KIEM_TRA", "DIEN_", "CAN_XAC_MINH", "CAN_DIEN")):
                    issues_heavy.append(f"QCD-25 ({cid}): Chua dien/xac nhan giay phep hop le ('{lic}') -> Hold")
                url_val = (row.get("url_or_owner") or "").strip()
                if not url_val or "CAN_DIEN" in url_val.upper():
                    issues_heavy.append(f"QCD-25 ({cid}): Thieu/chua dien url_or_owner ('{url_val}') -> Hold")

    # Kiem 10 clip x 20 frame (QCD-27)
    for i in range(1, 11):
        cid = f"c{i:02d}"
        cdir = FRAMES_DIR / cid
        if not cdir.exists():
            issues_minor.append(f"QCD-27 ({cid}): Khong ton tai thu muc frames/{cid}")
            continue
        jpgs = sorted(cdir.glob("*.jpg"))
        n_frames = len(jpgs)
        if n_frames != 20:
            issues_minor.append(f"QCD-27 ({cid}): Co {n_frames} frame (yeu cau dung 20)")
        bad_name = [p.name for p in jpgs if not re.search(r"_\d{3}\.jpg$", p.name)]
        if bad_name:
            issues_minor.append(f"QCD-27 ({cid}): Ten file khong dung mau %03d: {bad_name[:3]}")

        bad_width = 0
        dup_pairs = 0
        prev_sm = None
        for p in jpgs:
            im = cv2.imread(str(p))
            if im is None:
                issues_minor.append(f"QCD-27 ({cid}): Khong doc duoc anh {p.name}")
                continue
            if im.shape[1] != 1280:
                bad_width += 1
            sm = cv2.resize(im, (160, 90)).astype(np.float32)
            if prev_sm is not None and float(np.mean(np.abs(sm - prev_sm))) < 0.8:
                dup_pairs += 1
            prev_sm = sm
        if bad_width:
            issues_minor.append(f"QCD-27 ({cid}): {bad_width} frame khong rong dung 1280 px")
        if dup_pairs:
            issues_minor.append(f"QCD-27 ({cid}): Phat hien {dup_pairs} cap frame trung/tinh lien tiep")
        if cid not in src_rows:
            issues_heavy.append(f"QCD-25 ({cid}): Khong co dong tuong ung trong sources.csv")
        clip_stats.append({"clip_id": cid, "frames": n_frames, "bad_width": bad_width, "dup_pairs": dup_pairs})

    return {
        "clips_checked": len(clip_stats),
        "total_frames": sum(c["frames"] for c in clip_stats),
        "issues_heavy": issues_heavy,
        "issues_major": issues_major,
        "issues_minor": issues_minor,
        "sources": src_rows,
    }


# ============================================================================
# 3. DOC XML CVAT FOR VIDEO 1.1 & KIEM TRA QCV-21..24
# ============================================================================

def parse_points(pts_str: str) -> list[tuple[float, float]]:
    pts = []
    for pair in pts_str.strip().split(";"):
        if not pair.strip():
            continue
        x_s, y_s = pair.split(",")
        pts.append((float(x_s), float(y_s)))
    return pts


def parse_cvat_video_xml(xml_path: Path) -> dict[str, Any]:
    tree = ET.parse(xml_path)
    root = tree.getroot()
    tracks = []
    for tr in root.findall("track"):
        tid = int(tr.attrib.get("id", "0"))
        label = tr.attrib.get("label", "unknown")
        shapes = []
        for child in tr:
            tag = child.tag.lower()
            if tag not in ("box", "polygon", "polyline", "points"):
                continue
            frame = int(child.attrib["frame"])
            outside = child.attrib.get("outside", "0") == "1"
            occluded = child.attrib.get("occluded", "0") == "1"
            keyframe = child.attrib.get("keyframe", "0") == "1"
            attrs = {}
            for a in child.findall("attribute"):
                attrs[a.attrib["name"]] = (a.text or "").strip()
            item: dict[str, Any] = {
                "type": tag,
                "frame": frame,
                "outside": outside,
                "occluded": occluded,
                "keyframe": keyframe,
                "attrs": attrs,
            }
            if tag == "box":
                item["box"] = (
                    float(child.attrib["xtl"]),
                    float(child.attrib["ytl"]),
                    float(child.attrib["xbr"]),
                    float(child.attrib["ybr"]),
                )
            else:
                item["points"] = parse_points(child.attrib.get("points", ""))
            shapes.append(item)
        shapes.sort(key=lambda s: s["frame"])
        tracks.append({"id": tid, "label": label, "shapes": shapes})
    return {"path": xml_path, "tracks": tracks, "tree": tree}


def shape_center(s: dict[str, Any]) -> tuple[float, float]:
    if s["type"] == "box":
        x1, y1, x2, y2 = s["box"]
        return ((x1 + x2) / 2.0, (y1 + y2) / 2.0)
    pts = s.get("points", [])
    if not pts:
        return (0.0, 0.0)
    return (sum(p[0] for p in pts) / len(pts), sum(p[1] for p in pts) / len(pts))


def box_iou(b1: tuple[float, float, float, float], b2: tuple[float, float, float, float]) -> float:
    ix1, iy1 = max(b1[0], b2[0]), max(b1[1], b2[1])
    ix2, iy2 = min(b1[2], b2[2]), min(b1[3], b2[3])
    iw, ih = max(0.0, ix2 - ix1), max(0.0, iy2 - iy1)
    inter = iw * ih
    if inter <= 0:
        return 0.0
    a1 = max(0.0, b1[2] - b1[0]) * max(0.0, b1[3] - b1[1])
    a2 = max(0.0, b2[2] - b2[0]) * max(0.0, b2[3] - b2[1])
    union = a1 + a2 - inter
    return inter / union if union > 0 else 0.0


def polygon_iou(pts1: list[tuple[float, float]], pts2: list[tuple[float, float]], w: int = 1280, h: int = 720) -> float:
    if len(pts1) < 3 or len(pts2) < 3:
        return 0.0
    # Tinh IoU nhanh tren luoi thu nho 320x180 (sai so < 0.005, toc do cuc nhanh)
    sx, sy = 320.0 / w, 180.0 / h
    m1 = np.zeros((180, 320), dtype=np.uint8)
    m2 = np.zeros((180, 320), dtype=np.uint8)
    p1 = np.array([[int(round(x * sx)), int(round(y * sy))] for x, y in pts1], dtype=np.int32)
    p2 = np.array([[int(round(x * sx)), int(round(y * sy))] for x, y in pts2], dtype=np.int32)
    cv2.fillPoly(m1, [p1], 1)
    cv2.fillPoly(m2, [p2], 1)
    inter = int(np.logical_and(m1, m2).sum())
    union = int(np.logical_or(m1, m2).sum())
    return inter / union if union > 0 else 0.0


def resample_polyline(pts: list[tuple[float, float]], n_samples: int = 25) -> np.ndarray:
    arr = np.array(pts, dtype=np.float64)
    if len(arr) == 1:
        return np.repeat(arr, n_samples, axis=0)
    diffs = np.diff(arr, axis=0)
    seg_lens = np.hypot(diffs[:, 0], diffs[:, 1])
    cum = np.concatenate([[0.0], np.cumsum(seg_lens)])
    total = cum[-1]
    if total < 1e-6:
        return np.repeat(arr[:1], n_samples, axis=0)
    targets = np.linspace(0.0, total, n_samples)
    xs = np.interp(targets, cum, arr[:, 0])
    ys = np.interp(targets, cum, arr[:, 1])
    return np.stack([xs, ys], axis=1)


def polyline_distance_px(pts1: list[tuple[float, float]], pts2: list[tuple[float, float]]) -> float:
    if not pts1 or not pts2:
        return 999.0
    a = resample_polyline(pts1, 25)
    b = resample_polyline(pts2, 25)
    # Khoang cach Chamfer doi xung (px)
    dmat = np.hypot(a[:, None, 0] - b[None, :, 0], a[:, None, 1] - b[None, :, 1])
    return float(0.5 * (dmat.min(axis=1).mean() + dmat.min(axis=0).mean()))


def check_tracks_qc(parsed: dict[str, Any]) -> dict[str, Any]:
    qcv21_issues = []
    qcv22_flickers = 0
    qcv22_details = []
    qcv23_jitters = 0
    qcv24_occluded_frames = 0
    total_visible_shapes = 0
    class_counts: Counter[str] = Counter()

    # Gom tat ca visible shapes theo frame de bat trung lap track (QCV-21)
    by_frame: dict[int, list[tuple[int, str, dict[str, Any]]]] = defaultdict(list)

    for tr in parsed["tracks"]:
        tid = tr["id"]
        lbl = tr["label"]
        visible = [s for s in tr["shapes"] if not s["outside"]]
        if not visible:
            qcv21_issues.append(f"Track {tid} ({lbl}) khong co frame hien thi nao")
            continue

        class_counts[lbl] += 1
        total_visible_shapes += len(visible)
        qcv24_occluded_frames += sum(1 for s in visible if s["occluded"])
        for s in visible:
            by_frame[s["frame"]].append((tid, lbl, s))

        # QCV-22: Dem flicker thuoc tinh
        attr_keys = set()
        for s in visible:
            attr_keys.update(s["attrs"].keys())
        for ak in sorted(attr_keys):
            seq = [s["attrs"].get(ak, "") for s in visible]
            # Doi trang thai giua 2 frame lien tiep
            changes = [i for i in range(1, len(seq)) if seq[i] != seq[i - 1]]
            # Voi den giao thong, 1 lan doi that (vd: red->green) trong 4s la binh thuong;
            # neu quay nguoc lai (A->B->A) hoac doi >= 2 lan -> flicker!
            # Voi cac lop co dinh (lane, traffic_sign), moi lan doi thuoc tinh deu la flicker.
            if lbl == "traffic_light" and ak == "color":
                # Phat hien quay lai gia tri cu hoac >= 2 lan chuyen bat thuong
                seen_vals = [seq[0]]
                for idx_c in changes:
                    val = seq[idx_c]
                    if val in seen_vals:
                        qcv22_flickers += 1
                        qcv22_details.append(
                            f"Track {tid} ({lbl}.{ak}) flicker tai frame {visible[idx_c]['frame']}: {seq[idx_c-1]}->{val}"
                        )
                    seen_vals.append(val)
            else:
                if changes:
                    qcv22_flickers += len(changes)
                    qcv22_details.append(
                        f"Track {tid} ({lbl}.{ak}) nhay thuoc tinh {len(changes)} lan"
                    )

        # QCV-23: Kiem giat hinh ve (buoc nhay dot bien > 10 px so voi van toc trung binh)
        if len(visible) >= 3:
            centers = [shape_center(s) for s in visible]
            deltas = [
                math.hypot(centers[i][0] - centers[i - 1][0], centers[i][1] - centers[i - 1][1])
                for i in range(1, len(centers))
            ]
            med = float(np.median(deltas))
            for i, d in enumerate(deltas):
                if d > max(10.0, med + 15.0) and (visible[i + 1]["frame"] - visible[i]["frame"] == 1):
                    qcv23_jitters += 1

    # QCV-21: Kiem 2 track cung lop de khit nhau (IoU >= 0.85) tren cung 1 frame
    dup_track_pairs = set()
    for fr, items in by_frame.items():
        for i in range(len(items)):
            for j in range(i + 1, len(items)):
                tid1, l1, s1 = items[i]
                tid2, l2, s2 = items[j]
                if l1 != l2 or s1["type"] != s2["type"]:
                    continue
                if s1["type"] == "box" and box_iou(s1["box"], s2["box"]) >= 0.85:
                    dup_track_pairs.add((min(tid1, tid2), max(tid1, tid2), l1))
    for p in sorted(dup_track_pairs):
        qcv21_issues.append(f"Track {p[0]} & {p[1]} ({p[2]}) de khit IoU>=0.85 (nghi trung/tach ID)")

    return {
        "file": parsed["path"].name,
        "num_tracks": len(parsed["tracks"]),
        "total_shapes": total_visible_shapes,
        "class_counts": dict(class_counts),
        "qcv21_count": len(qcv21_issues),
        "qcv21_issues": qcv21_issues,
        "qcv22_flickers": qcv22_flickers,
        "qcv22_details": qcv22_details,
        "qcv23_jitters": qcv23_jitters,
        "qcv24_occluded_frames": qcv24_occluded_frames,
    }


# ============================================================================
# 4. DO DONG THUAN IAA (F1, POLYLINE PX, COHEN'S KAPPA, ID SWITCH, FLICKER)
# ============================================================================

def cohen_kappa(y1: list[str], y2: list[str]) -> float | None:
    if not y1 or len(y1) != len(y2):
        return None
    n = len(y1)
    po = sum(1 for a, b in zip(y1, y2) if a == b) / n
    c1, c2 = Counter(y1), Counter(y2)
    labels = set(c1.keys()) | set(c2.keys())
    pe = sum((c1[k] / n) * (c2[k] / n) for k in labels)
    if abs(1.0 - pe) < 1e-9:
        return 1.0 if po >= 1.0 - 1e-9 else 0.0
    return (po - pe) / (1.0 - pe)


def compute_iaa_pair(p1: dict[str, Any], p2: dict[str, Any]) -> dict[str, Any]:
    # Gom visible shapes theo frame -> (track_id, label, shape)
    def index_by_frame(parsed: dict[str, Any]):
        d = defaultdict(list)
        for tr in parsed["tracks"]:
            for s in tr["shapes"]:
                if not s["outside"]:
                    d[s["frame"]].append((tr["id"], tr["label"], s))
        return d

    f1_map = index_by_frame(p1)
    f2_map = index_by_frame(p2)
    all_frames = sorted(set(f1_map.keys()) | set(f2_map.keys()))

    tp_cls: Counter[str] = Counter()
    fp_cls: Counter[str] = Counter()
    fn_cls: Counter[str] = Counter()
    lane_dists: list[float] = []
    attr_pairs: dict[str, tuple[list[str], list[str]]] = defaultdict(lambda: ([], []))

    # Theo doi anh xa (tid1 -> tid2) qua cac frame de dem ID switch
    prev_tid1_to_tid2: dict[int, int] = {}
    id_switches = 0

    for fr in all_frames:
        items1 = f1_map[fr]
        items2 = f2_map[fr]
        labels = set(x[1] for x in items1) | set(x[1] for x in items2)

        for lbl in labels:
            a_list = [x for x in items1 if x[1] == lbl]
            b_list = [x for x in items2 if x[1] == lbl]

            # Tinh ma tran do tuong dong
            candidates = []
            for ia, (tid1, _, s1) in enumerate(a_list):
                for ib, (tid2, _, s2) in enumerate(b_list):
                    if s1["type"] == "box" and s2["type"] == "box":
                        score = box_iou(s1["box"], s2["box"])
                        if score >= 0.5:
                            candidates.append((score, ia, ib, None))
                    elif s1["type"] == "polygon" and s2["type"] == "polygon":
                        score = polygon_iou(s1["points"], s2["points"])
                        if score >= 0.5:
                            candidates.append((score, ia, ib, None))
                    elif s1["type"] == "polyline" and s2["type"] == "polyline":
                        dist = polyline_distance_px(s1["points"], s2["points"])
                        if dist <= 15.0:
                            candidates.append((1.0 / (1.0 + dist), ia, ib, dist))

            # Greedy matching theo score cao nhat
            candidates.sort(key=lambda x: x[0], reverse=True)
            used_a, used_b = set(), set()
            for score, ia, ib, dist in candidates:
                if ia in used_a or ib in used_b:
                    continue
                used_a.add(ia)
                used_b.add(ib)
                tp_cls[lbl] += 1
                tid1, _, s1 = a_list[ia]
                tid2, _, s2 = b_list[ib]

                if dist is not None:
                    lane_dists.append(dist)

                # Thuoc tinh chung de tinh Cohen's kappa
                for ak in set(s1["attrs"].keys()) & set(s2["attrs"].keys()):
                    attr_pairs[f"{lbl}.{ak}"][0].append(s1["attrs"][ak])
                    attr_pairs[f"{lbl}.{ak}"][1].append(s2["attrs"][ak])

                # Dem ID switch
                if tid1 in prev_tid1_to_tid2 and prev_tid1_to_tid2[tid1] != tid2:
                    id_switches += 1
                prev_tid1_to_tid2[tid1] = tid2

            fp_cls[lbl] += len(a_list) - len(used_a)
            fn_cls[lbl] += len(b_list) - len(used_b)

    f1_per_class = {}
    all_labels = sorted(set(tp_cls.keys()) | set(fp_cls.keys()) | set(fn_cls.keys()))
    for lbl in all_labels:
        tp, fp, fn = tp_cls[lbl], fp_cls[lbl], fn_cls[lbl]
        denom = 2 * tp + fp + fn
        f1_per_class[lbl] = (2 * tp / denom) if denom > 0 else 0.0

    tot_tp, tot_fp, tot_fn = sum(tp_cls.values()), sum(fp_cls.values()), sum(fn_cls.values())
    tot_denom = 2 * tot_tp + tot_fp + tot_fn
    f1_overall = (2 * tot_tp / tot_denom) if tot_denom > 0 else 0.0

    kappas = {}
    all_y1, all_y2 = [], []
    for k, (y1, y2) in attr_pairs.items():
        kappas[k] = cohen_kappa(y1, y2)
        all_y1.extend([f"{k}={v}" for v in y1])
        all_y2.extend([f"{k}={v}" for v in y2])
    kappa_overall = cohen_kappa(all_y1, all_y2)

    qc1 = check_tracks_qc(p1)
    qc2 = check_tracks_qc(p2)

    return {
        "file1": p1["path"].name,
        "file2": p2["path"].name,
        "f1_overall": f1_overall,
        "f1_per_class": f1_per_class,
        "lane_mean_px": float(np.mean(lane_dists)) if lane_dists else None,
        "kappa_overall": kappa_overall,
        "kappa_per_attr": kappas,
        "id_switches": id_switches,
        "flickers_total": qc1["qcv22_flickers"] + qc2["qcv22_flickers"],
    }


# ============================================================================
# 5. GOP DATASET (10 CLIP -> 200 FRAME) & XUAT BAO CAO TONG HOP
# ============================================================================

def extract_clip_id(filename: str) -> str | None:
    m = re.search(r"(c(?:0[1-9]|10))", filename.lower())
    return m.group(1) if m else None


def merge_annotations(parsed_by_clip: dict[str, list[dict[str, Any]]]) -> Path:
    MERGED_DIR.mkdir(parents=True, exist_ok=True)
    root = ET.Element("annotations")
    ET.SubElement(root, "version").text = "1.1"
    meta = ET.SubElement(root, "meta")
    task = ET.SubElement(meta, "task")
    ET.SubElement(task, "name").text = "AI20K_Day20_Merged_200Frames"
    ET.SubElement(task, "size").text = "200"
    ET.SubElement(task, "mode").text = "interpolation"

    next_tid = 0
    selected_sources = []

    for i in range(1, 11):
        cid = f"c{i:02d}"
        offset = (i - 1) * 20
        candidates = parsed_by_clip.get(cid, [])
        if not candidates:
            continue
        # Uu tien file _gold.xml -> file _r2.xml -> file dau tien
        chosen = sorted(
            candidates,
            key=lambda p: (
                0 if "gold" in p["path"].name.lower() else (1 if "_r2" in p["path"].name.lower() else 2),
                p["path"].name,
            ),
        )[0]
        selected_sources.append((cid, chosen["path"].name, offset))

        src_root = chosen["tree"].getroot()
        for tr in src_root.findall("track"):
            new_tr = ET.SubElement(root, "track", {
                "id": str(next_tid),
                "label": tr.attrib.get("label", "unknown"),
                "source": f"{cid}:{chosen['path'].stem}",
            })
            next_tid += 1
            for child in tr:
                new_attrib = dict(child.attrib)
                if "frame" in new_attrib:
                    new_attrib["frame"] = str(int(new_attrib["frame"]) + offset)
                new_child = ET.SubElement(new_tr, child.tag, new_attrib)
                for a in child.findall("attribute"):
                    na = ET.SubElement(new_child, "attribute", dict(a.attrib))
                    na.text = a.text

    out_xml = MERGED_DIR / "merged_annotations.xml"
    ET.indent(root, space="  ")
    ET.ElementTree(root).write(out_xml, encoding="utf-8", xml_declaration=True)
    return out_xml


def write_reports(
    ds_qc: dict[str, Any],
    track_qcs: list[dict[str, Any]],
    iaa_results: list[dict[str, Any]],
    merged_xml: Path | None,
) -> None:
    MERGED_DIR.mkdir(parents=True, exist_ok=True)
    summary_md = MERGED_DIR / "summary_report.md"

    # Tinh tong loi de goi y Release / Hold / Rework theo dung 5 buoc de Lab
    total_shapes = sum(q["total_shapes"] for q in track_qcs)
    total_qcv_major = sum(q["qcv21_count"] + q["qcv22_flickers"] for q in track_qcs)
    total_qcv_minor = sum(q["qcv23_jitters"] for q in track_qcs)
    major_pct = (100.0 * total_qcv_major / total_shapes) if total_shapes > 0 else 0.0

    heavy_non_qcd25 = [x for x in ds_qc["issues_heavy"] if not x.startswith("QCD-25")]
    qcd25_issues = [x for x in ds_qc["issues_heavy"] if x.startswith("QCD-25")]

    if total_shapes < 60:
        decision = "CHƯA ĐỦ MẪU KIỂM (< 60 nhãn) — Cần gán & kiểm thêm"
    elif heavy_non_qcd25:
        decision = "Rework (có lỗi nặng ngoài QCD-25)"
    elif major_pct > 5.0:
        decision = f"Rework (lỗi chính {major_pct:.1f}% > 5%)"
    elif qcd25_issues:
        decision = "Hold (cần bổ sung/xác nhận thông tin giấy phép QCD-25 trong sources.csv)"
    else:
        decision = "Release (đạt ngưỡng mẫu kiểm, 0 lỗi nặng, lỗi chính ≤ 5%)"

    lines = [
        "# Báo Cáo Kiểm Tra QC 2, Đồng Thuận IAA & Gộp Dataset — Lab Ngày 20",
        "",
        "## 1. Kiểm tra Dữ liệu (`QCD-25`, `QCD-27`)",
        f"- **Số clip / frame đã kiểm:** `{ds_qc['clips_checked']}` clip / `{ds_qc['total_frames']}` frame",
        f"- **Lỗi nặng (`QCD-25`):** `{len(ds_qc['issues_heavy'])}`",
        f"- **Lỗi nhẹ (`QCD-27`):** `{len(ds_qc['issues_minor'])}`",
    ]
    for err in ds_qc["issues_heavy"] + ds_qc["issues_minor"]:
        lines.append(f"  - ⚠️ {err}")

    lines += [
        "",
        "## 2. Kiểm tra Chất lượng Video Track (`QCV-21..24`) từng File / Thành viên",
        "| File XML | Số Track | Số Hình | QCV-21 (ID) | QCV-22 (Flicker) | QCV-23 (Giật) | QCV-24 (Occluded) |",
        "| :--- | :---: | :---: | :---: | :---: | :---: | :---: |",
    ]
    for q in track_qcs:
        lines.append(
            f"| `{q['file']}` | {q['num_tracks']} | {q['total_shapes']} | {q['qcv21_count']} | {q['qcv22_flickers']} | {q['qcv23_jitters']} | {q['qcv24_occluded_frames']} |"
        )
    if not track_qcs:
        lines.append("| *(Chưa có file XML nào trong `cvat_export/`)* | 0 | 0 | 0 | 0 | 0 | 0 |")

    lines += [
        "",
        "## 3. Đo Đồng thuận (IAA) trên các Overlap Clip",
    ]
    iaa_lines = [
        "# Báo Cáo Đo Mức Đồng Thuận (IAA) — Lab Ngày 20",
        "",
    ]
    if iaa_results:
        tbl_hdr = [
            "| Cặp file so sánh | F1 tổng | Độ lệch vạch (px) | Cohen's kappa | ID switch | Flicker |",
            "| :--- | :---: | :---: | :---: | :---: | :---: |",
        ]
        lines += tbl_hdr
        iaa_lines += tbl_hdr
        low_points = []
        for r in iaa_results:
            px_s = f"{r['lane_mean_px']:.2f} px" if r["lane_mean_px"] is not None else "N/A"
            kp_s = f"{r['kappa_overall']:.3f}" if r["kappa_overall"] is not None else "N/A"
            row = f"| `{r['file1']}` vs `{r['file2']}` | **{r['f1_overall']:.3f}** | {px_s} | {kp_s} | {r['id_switches']} | {r['flickers_total']} |"
            lines.append(row)
            iaa_lines.append(row)
            for cls, val in r["f1_per_class"].items():
                low_points.append((val, f"Lớp `{cls}` ({r['file1']} vs {r['file2']}): F1 = {val:.3f}"))
            for ak, kv in r["kappa_per_attr"].items():
                if kv is not None:
                    low_points.append((kv, f"Thuộc tính `{ak}` ({r['file1']} vs {r['file2']}): kappa = {kv:.3f}"))

        low_points.sort(key=lambda x: x[0])
        # Them dong trung binh toan nhom theo tung clip/round neu co >= 2 cap
        by_cr: dict[tuple[str, str], list[dict[str, Any]]] = defaultdict(list)
        for r in iaa_results:
            by_cr[(r.get("clip_id", "all"), r.get("round", "R1"))].append(r)
        if any(len(v) > 1 for v in by_cr.values()):
            avg_hdr = [
                "",
                "### Tổng hợp trung bình toàn nhóm (từ tất cả các cặp annotator)",
                "| Clip · Round | Số cặp | F1 trung bình | Độ lệch vạch TB (px) | Kappa TB | Tổng ID switch | Tổng Flicker |",
                "| :--- | :---: | :---: | :---: | :---: | :---: | :---: |",
            ]
            lines += avg_hdr
            iaa_lines += avg_hdr
            for (cid, rlbl), grp in sorted(by_cr.items()):
                af1 = float(np.mean([x["f1_overall"] for x in grp]))
                pxs = [x["lane_mean_px"] for x in grp if x["lane_mean_px"] is not None]
                kps = [x["kappa_overall"] for x in grp if x["kappa_overall"] is not None]
                apx = f"{np.mean(pxs):.2f} px" if pxs else "N/A"
                akp = f"{np.mean(kps):.3f}" if kps else "N/A"
                sid = sum(x["id_switches"] for x in grp)
                sfl = sum(x["flickers_total"] for x in grp)
                arow = f"| `{cid}` · {rlbl} | {len(grp)} | **{af1:.3f}** | {apx} | {akp} | {sid} | {sfl} |"
                lines.append(arow)
                iaa_lines.append(arow)

        iaa_lines += ["", "## Top 3 chỗ đồng thuận thấp nhất (đưa vào Task 5 xử lý & gửi Form CR)"]
        for idx, (_, desc) in enumerate(low_points[:3], start=1):
            iaa_lines.append(f"{idx}. {desc}")
    else:
        msg = "*Chưa có cặp file cùng `clip_id` (ví dụ `c01` của 2 người) trong `cvat_export/` để tính IAA.*"
        lines.append(msg)
        iaa_lines.append(msg)

    lines += [
        "",
        "## 4. Kết quả Gộp Dataset & Gợi ý Quyết định (Luật 5 bước)",
        f"- **File XML gộp 200 frame:** `{merged_xml.relative_to(BASE_DIR) if merged_xml else 'Chưa tạo'}`",
        f"- **Tổng số hình đã kiểm tự động:** `{total_shapes}` · **Lỗi chính (QCV-21+22):** `{total_qcv_major}` ({major_pct:.2f}%) · **Lỗi nhẹ (QCV-23):** `{total_qcv_minor}`",
        f"- **Gợi ý quyết định:** **{decision}**",
    ]

    summary_md.write_text("\n".join(lines) + "\n", encoding="utf-8")
    IAA_REPORT_MD.write_text("\n".join(iaa_lines) + "\n", encoding="utf-8")
    print(f"\n[OK] Da xuat bao cao tong hop: {summary_md}")
    print(f"[OK] Da xuat bao cao IAA:      {IAA_REPORT_MD}")
    print(f"[GOI Y QUYET DINH]: {decision}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Tai nhan CVAT -> Kiem QC 2 -> Do IAA -> Gop 200 frame.")
    parser.add_argument("--download", action="store_true", help="Tu dong tai file XML 1.1 tu CVAT API theo cvat_manifest.json.")
    parser.add_argument("--round", type=int, choices=[1, 2], default=None, help="Loc tai rieng Round 1 hoac Round 2.")
    parser.add_argument("--local", action="store_true", help="Chi kiem & gop tu cac file .xml co san trong cvat_export/.")
    args = parser.parse_args()

    if args.download and not args.local:
        download_annotations_from_cvat(round_filter=args.round)

    print("\n=== 1. KIEM TRA DATASET (QCD-25, QCD-27) ===")
    ds_qc = check_dataset_qc()
    print(f"  Clips: {ds_qc['clips_checked']} | Frames: {ds_qc['total_frames']} | Loi nang: {len(ds_qc['issues_heavy'])} | Loi nhe: {len(ds_qc['issues_minor'])}")

    EXPORT_DIR.mkdir(parents=True, exist_ok=True)
    xml_files = sorted(EXPORT_DIR.glob("*.xml"))
    print(f"\n=== 2. KIEM TRA TRACKS & DO IAA ({len(xml_files)} file XML trong cvat_export/) ===")

    parsed_by_clip: dict[str, list[dict[str, Any]]] = defaultdict(list)
    track_qcs: list[dict[str, Any]] = []
    for xf in xml_files:
        parsed = parse_cvat_video_xml(xf)
        qc = check_tracks_qc(parsed)
        track_qcs.append(qc)
        cid = extract_clip_id(xf.name)
        if cid:
            parsed_by_clip[cid].append(parsed)
        print(
            f"  - {xf.name}: {qc['num_tracks']} tracks, {qc['total_shapes']} shapes | "
            f"QCV-21={qc['qcv21_count']}, Flicker={qc['qcv22_flickers']}, Jitter={qc['qcv23_jitters']}"
        )

    iaa_results: list[dict[str, Any]] = []
    for cid, plist in sorted(parsed_by_clip.items()):
        # Loai file gold ra khoi cap so sanh annotator-vs-annotator; tinh tat ca cac cap trong 4 thanh vien
        r1_list = [p for p in plist if "gold" not in p["path"].name.lower() and "_r2" not in p["path"].name.lower()]
        r2_list = [p for p in plist if "gold" not in p["path"].name.lower() and "_r2" in p["path"].name.lower()]
        for rlabel, grp in (("R1", r1_list), ("R2", r2_list)):
            if len(grp) >= 2:
                pair_res = []
                for p_a, p_b in itertools.combinations(grp, 2):
                    res = compute_iaa_pair(p_a, p_b)
                    res["clip_id"] = cid
                    res["round"] = rlabel
                    iaa_results.append(res)
                    pair_res.append(res)
                    print(
                        f"  [IAA {cid} {rlabel}] {res['file1']} vs {res['file2']} -> "
                        f"F1={res['f1_overall']:.3f}, kappa={res['kappa_overall']}, "
                        f"lane_px={res['lane_mean_px']}, ID_sw={res['id_switches']}, Flicker={res['flickers_total']}"
                    )
                if len(pair_res) > 1:
                    avg_f1 = float(np.mean([x["f1_overall"] for x in pair_res]))
                    px_vals = [x["lane_mean_px"] for x in pair_res if x["lane_mean_px"] is not None]
                    kp_vals = [x["kappa_overall"] for x in pair_res if x["kappa_overall"] is not None]
                    avg_px = f"{np.mean(px_vals):.2f}px" if px_vals else "N/A"
                    avg_kp = f"{np.mean(kp_vals):.3f}" if kp_vals else "N/A"
                    print(
                        f"  ==> [TRUNG BINH NHOM {cid} {rlabel} ({len(pair_res)} cap)] "
                        f"F1={avg_f1:.3f}, lane_px={avg_px}, kappa={avg_kp}"
                    )

    merged_xml = merge_annotations(parsed_by_clip) if xml_files else None
    if merged_xml:
        print(f"\n=== 3. DA GOP DATASET -> {merged_xml.relative_to(BASE_DIR)} ===")

    write_reports(ds_qc, track_qcs, iaa_results, merged_xml)


if __name__ == "__main__":
    main()
