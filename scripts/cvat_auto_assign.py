#!/usr/bin/env python3
"""
Lab Ngay 20 (Road/SVM) - Tu dong nhap Ho ten & Ma hoc vien va chia 12 Job (Round 1) / 4 Job (Round 2) len CVAT.

Chuc nang:
  1. Nhap thong tin 4 thanh vien (Ho ten, Ma hoc vien, CVAT username) - luu vao team_config.json.
  2. Ket noi CVAT REST API v2 (tuong thich app.cvat.ai va CVAT self-hosted):
     - Tao Project chung kem 5 nhan Road v2.0 tu cvat_labels_road_v0.json.
     - Tu dong tao 12 Task/Job Round 1 (2 overlap cho Annotator 1 & 2 + 8 clip rieng: 3/3/1/1)
       hoac 4 Task/Job Round 2 (doi vai cho Reviewer & Guideline Owner).
     - Upload du 20 frame JPG (1280x720) cho moi task theo thu tu lexicographical.
     - Tu dong gan Assignee tren CVAT dung user_id cua tung thanh vien.
     - Luu cvat_manifest.json va xuat bang link Job CVAT (phan_cong_cvat.md) gui nhom chat.
  3. Che do --offline: khong can API, van dong goi lai 12 file .zip mang ten chuan
     <team>_<clip>_<mahv>.zip + xuat bang phan cong de keo tha tay.
"""

from __future__ import annotations

import argparse
import getpass
import json
import os
import re
import sys
import time
import unicodedata
import zipfile
from pathlib import Path
from typing import Any

import requests

BASE_DIR = Path(__file__).resolve().parent.parent
FRAMES_DIR = BASE_DIR / "frames"
LABELS_FILE = BASE_DIR / "cvat_labels_road_v0.json"
TEAM_CONFIG_FILE = BASE_DIR / "team_config.json"
MANIFEST_FILE = BASE_DIR / "cvat_manifest.json"
ASSIGN_MD_FILE = BASE_DIR / "phan_cong_cvat.md"

DEFAULT_MEMBERS = [
    {
        "slot": "m1",
        "full_name": "Nguyễn Bá Duy",
        "student_id": "",
        "cvat_username": "",
        "role_r1": "Annotator + Data Lead",
        "role_r2": "Reviewer R2 (Gold c02, QC 2 & Memo)",
        "clips_r1": ["c02", "c09", "c03"],
        "clips_r2": ["c01"],
    },
    {
        "slot": "m2",
        "full_name": "Hoàng Nhật Anh",
        "student_id": "",
        "cvat_username": "",
        "role_r1": "Annotator + Pre-label & IAA Lead",
        "role_r2": "Guideline Owner R2 (v1, Changelog & IAA v1)",
        "clips_r1": ["c02", "c04", "c06"],
        "clips_r2": ["c01"],
    },
    {
        "slot": "m3",
        "full_name": "Nguyễn Đức Cường",
        "student_id": "",
        "cvat_username": "",
        "role_r1": "Annotator + Reviewer R1 (QC chéo & Ảnh CR)",
        "role_r2": "Annotator R2 + Gold Lead (c01)",
        "clips_r1": ["c01", "c05", "c07"],
        "clips_r2": ["c02"],
    },
    {
        "slot": "m4",
        "full_name": "Phạm Mạnh Hùng",
        "student_id": "",
        "cvat_username": "",
        "role_r1": "Annotator + Guideline Owner R1 (v0, Edge-cases & CR)",
        "role_r2": "Annotator R2 + Biên tập 5 Slide Present",
        "clips_r1": ["c01", "c08", "c10"],
        "clips_r2": ["c02"],
    },
]

OVERLAP_CLIPS = {"c01", "c02"}


def slugify_ascii(text: str) -> str:
    text = text.replace("đ", "d").replace("Đ", "D")
    norm = unicodedata.normalize("NFKD", text)
    ascii_text = norm.encode("ascii", "ignore").decode("ascii")
    ascii_text = re.sub(r"[^a-zA-Z0-9]+", "_", ascii_text).strip("_").lower()
    return ascii_text or "member"


def short_name(full_name: str) -> str:
    parts = slugify_ascii(full_name).split("_")
    return parts[-1] if parts else "user"


def prompt_default(label: str, default: str = "") -> str:
    suffix = f" [{default}]" if default else ""
    val = input(f"{label}{suffix}: ").strip()
    return val if val else default


def load_or_input_team_config(reconfigure: bool = False) -> dict[str, Any]:
    if TEAM_CONFIG_FILE.exists() and not reconfigure:
        cfg = json.loads(TEAM_CONFIG_FILE.read_text(encoding="utf-8"))
        print(f"\nDa tim thay cau hinh nhom tai: {TEAM_CONFIG_FILE.name}")
        print(f"  Ma nhom: {cfg.get('team_code')}")
        for m in cfg.get("members", []):
            print(
                f"  - {m['full_name']} | Ma HV: {m['student_id']} | CVAT: {m['cvat_username'] or '(chua nhap)'} | R1: {m['role_r1']}"
            )
        ans = input("Dung lai cau hinh nay? (Y/n): ").strip().lower()
        if ans in ("", "y", "yes"):
            return cfg

    print("\n=== NHAP THONG TIN NHOM & 4 THANH VIEN ===")
    team_code = slugify_ascii(prompt_default("Ma nhom (VD: team04, nhom2)", "team01"))
    members = []
    for idx, dm in enumerate(DEFAULT_MEMBERS, start=1):
        print(f"\n--- Thanh vien {idx} ({dm['role_r1']} -> R2: {dm['role_r2']}) ---")
        full_name = prompt_default("  Ho va ten", dm["full_name"])
        student_id = ""
        while not student_id:
            student_id = prompt_default("  Ma hoc vien (VD: HV001 / AI20K01)", dm["student_id"])
            if not student_id:
                print("  [!] Vui long nhap Ma hoc vien de gan vao ten job/file.")
        cvat_user = prompt_default("  CVAT username (bo trong neu giong Ma HV / tim sau)", dm["cvat_username"])
        entry = dict(dm)
        entry["full_name"] = full_name
        entry["student_id"] = re.sub(r"[^a-zA-Z0-9_-]", "", student_id)
        entry["cvat_username"] = cvat_user
        entry["short_tag"] = f"{entry['student_id']}_{short_name(full_name)}"
        members.append(entry)

    cfg = {"team_code": team_code, "members": members}
    TEAM_CONFIG_FILE.write_text(json.dumps(cfg, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"\n[OK] Da luu cau hinh nhom vao {TEAM_CONFIG_FILE}")
    return cfg


def build_job_plan(cfg: dict[str, Any], round_num: int) -> list[dict[str, Any]]:
    team = cfg["team_code"]
    plan = []
    key = "clips_r1" if round_num == 1 else "clips_r2"
    suffix = "" if round_num == 1 else "_r2"
    for m in cfg["members"]:
        for cid in m.get(key, []):
            is_ov = cid in OVERLAP_CLIPS
            task_name = f"{team}_{cid}_{m['student_id']}_{short_name(m['full_name'])}{suffix}"
            plan.append(
                {
                    "task_name": task_name,
                    "clip_id": cid,
                    "round": round_num,
                    "is_overlap": is_ov,
                    "subset": "Overlap" if is_ov else "Private",
                    "member_slot": m["slot"],
                    "full_name": m["full_name"],
                    "student_id": m["student_id"],
                    "cvat_username": m["cvat_username"],
                    "role": m["role_r1"] if round_num == 1 else m["role_r2"],
                }
            )
    return plan


class CvatClient:
    """Client nhe goi CVAT REST API v2 (tuong thich CVAT Cloud & Self-hosted)."""

    def __init__(self, base_url: str, username: str, password: str, org: str = ""):
        self.base_url = base_url.rstrip("/")
        self.org = org.strip()
        self.session = requests.Session()
        self.session.headers.update({"Accept": "application/vnd.cvat+json, application/json;q=0.9, */*;q=0.8"})
        self.login(username, password)

    def _params(self, extra: dict[str, Any] | None = None) -> dict[str, Any]:
        p = dict(extra or {})
        if self.org:
            p["org"] = self.org
        return p

    def login(self, username: str, password: str) -> None:
        resp = self.session.post(
            f"{self.base_url}/api/auth/login",
            json={"username": username, "password": password},
            timeout=20,
        )
        if resp.status_code >= 400:
            raise RuntimeError(f"Dang nhap CVAT that bai ({resp.status_code}): {resp.text}")
        data = resp.json()
        token = data.get("key")
        if token:
            self.session.headers["Authorization"] = f"Token {token}"
        # Lay CSRF token neu co
        csrf = self.session.cookies.get("csrftoken")
        if csrf:
            self.session.headers["X-CSRFToken"] = csrf
        print(f"[OK] Da dang nhap CVAT: {self.base_url} (user={username}, org={self.org or 'personal'})")

    def find_user(self, query: str) -> list[dict[str, Any]]:
        if not query:
            return []
        resp = self.session.get(
            f"{self.base_url}/api/users",
            params=self._params({"search": query, "page_size": 10}),
            timeout=15,
        )
        if resp.status_code >= 400:
            return []
        return resp.json().get("results", [])

    def list_my_projects(self) -> list[dict[str, Any]]:
        resp = self.session.get(
            f"{self.base_url}/api/projects",
            params=self._params({"page_size": 50}),
            timeout=15,
        )
        resp.raise_for_status()
        return resp.json().get("results", [])

    def create_project(self, name: str, labels: list[dict[str, Any]]) -> dict[str, Any]:
        resp = self.session.post(
            f"{self.base_url}/api/projects",
            params=self._params(),
            json={"name": name, "labels": labels},
            timeout=30,
        )
        if resp.status_code >= 400:
            raise RuntimeError(f"Tao Project that bai ({resp.status_code}): {resp.text}")
        return resp.json()

    def get_project_labels(self, project_id: int) -> list[dict[str, Any]]:
        resp = self.session.get(
            f"{self.base_url}/api/labels",
            params=self._params({"project_id": project_id, "page_size": 100}),
            timeout=20,
        )
        resp.raise_for_status()
        return resp.json().get("results", [])

    def sync_project_labels(self, project_id: int, desired_labels: list[dict[str, Any]]) -> None:
        existing = {lb["name"]: lb for lb in self.get_project_labels(project_id)}

        # Step 1: Delete removed or shrunk/incompatible attributes first (CVAT 2.x forbids shrinking select values in-place)
        del_payload = []
        for dl in desired_labels:
            if dl["name"] not in existing:
                continue
            old_lb = existing[dl["name"]]
            old_attrs = {a["name"]: a for a in old_lb.get("attributes", [])}
            desired_by_name = {da["name"]: da for da in dl.get("attributes", [])}
            attrs_to_del = []
            for oa_name, oa in old_attrs.items():
                if oa_name not in desired_by_name:
                    attrs_to_del.append({"id": oa["id"], "deleted": True})
                else:
                    da = desired_by_name[oa_name]
                    old_vals = list(oa.get("values", []))
                    new_vals = list(da.get("values", []))
                    # If any old value is removed or input_type/mutable changed -> delete & recreate cleanly
                    if (
                        any(v not in new_vals for v in old_vals)
                        or oa.get("input_type") != da.get("input_type")
                        or bool(oa.get("mutable")) != bool(da.get("mutable"))
                    ):
                        attrs_to_del.append({"id": oa["id"], "deleted": True})
            if attrs_to_del:
                del_payload.append({"id": old_lb["id"], "name": old_lb["name"], "attributes": attrs_to_del})

        if del_payload:
            r1 = self.session.patch(
                f"{self.base_url}/api/projects/{project_id}",
                params=self._params(),
                json={"labels": del_payload},
                timeout=30,
            )
            if r1.status_code >= 400:
                raise RuntimeError(f"Xoa thuoc tinh cu cua Project {project_id} that bai ({r1.status_code}): {r1.text}")
            existing = {lb["name"]: lb for lb in self.get_project_labels(project_id)}

        # Step 2: Upsert all desired labels & attributes cleanly
        payload_labels = []
        for dl in desired_labels:
            item = dict(dl)
            if dl["name"] in existing:
                old_lb = existing[dl["name"]]
                item["id"] = old_lb["id"]
                old_attrs = {a["name"]: a for a in old_lb.get("attributes", [])}
                new_attrs = []
                for da in dl.get("attributes", []):
                    a_item = dict(da)
                    if da["name"] in old_attrs:
                        a_item["id"] = old_attrs[da["name"]]["id"]
                    new_attrs.append(a_item)
                item["attributes"] = new_attrs
            payload_labels.append(item)
        resp = self.session.patch(
            f"{self.base_url}/api/projects/{project_id}",
            params=self._params(),
            json={"labels": payload_labels},
            timeout=30,
        )
        if resp.status_code >= 400:
            raise RuntimeError(f"Dong bo nhan Project {project_id} that bai ({resp.status_code}): {resp.text}")
        print(f"[OK] Da dong bo {len(desired_labels)} nhan Road v2.0/Day 11 cho Project ID={project_id}")

    def create_task(
        self,
        name: str,
        project_id: int,
        subset: str,
        assignee_id: int | None = None,
    ) -> dict[str, Any]:
        payload: dict[str, Any] = {
            "name": name,
            "project_id": project_id,
            "subset": subset,
        }
        if assignee_id is not None:
            payload["assignee_id"] = assignee_id
        resp = self.session.post(
            f"{self.base_url}/api/tasks",
            params=self._params(),
            json=payload,
            timeout=30,
        )
        if resp.status_code >= 400:
            raise RuntimeError(f"Tao Task '{name}' that bai ({resp.status_code}): {resp.text}")
        return resp.json()

    def upload_frames_to_task(self, task_id: int, frame_paths: list[Path]) -> None:
        files = []
        opened = []
        try:
            for idx, fp in enumerate(sorted(frame_paths)):
                fobj = open(fp, "rb")
                opened.append(fobj)
                files.append((f"client_files[{idx}]", (fp.name, fobj, "image/jpeg")))

            data = {
                "image_quality": "92",
                "sorting_method": "lexicographical",
                "use_zip_chunks": "true",
                "use_cache": "true",
            }
            resp = self.session.post(
                f"{self.base_url}/api/tasks/{task_id}/data",
                params=self._params(),
                data=data,
                files=files,
                timeout=120,
            )
            if resp.status_code >= 400:
                raise RuntimeError(f"Upload anh cho task {task_id} that bai ({resp.status_code}): {resp.text}")
            res_json = resp.json() if resp.text.strip() else {}
            rq_id = res_json.get("rq_id")
            self._wait_upload(task_id, rq_id)
        finally:
            for fobj in opened:
                fobj.close()

    def _wait_upload(self, task_id: int, rq_id: str | None = None, timeout_sec: int = 120) -> None:
        deadline = time.time() + timeout_sec
        while time.time() < deadline:
            if rq_id:
                r = self.session.get(f"{self.base_url}/api/requests/{rq_id}", params=self._params(), timeout=15)
                if r.status_code == 200:
                    st = r.json().get("status", "").lower()
                    if st == "finished":
                        return
                    if st == "failed":
                        raise RuntimeError(f"CVAT xu ly anh that bai: {r.text}")
                    time.sleep(1.5)
                    continue
            r = self.session.get(f"{self.base_url}/api/tasks/{task_id}/status", params=self._params(), timeout=15)
            if r.status_code == 200:
                st = r.json().get("state", "").lower()
                if st == "finished":
                    return
                if st == "failed":
                    raise RuntimeError(f"CVAT xu ly task {task_id} that bai: {r.text}")
            time.sleep(1.5)
        raise TimeoutError(f"Qua thoi gian cho CVAT xu ly anh cua task {task_id}")

    def get_task_jobs(self, task_id: int) -> list[dict[str, Any]]:
        resp = self.session.get(
            f"{self.base_url}/api/jobs",
            params=self._params({"task_id": task_id}),
            timeout=15,
        )
        resp.raise_for_status()
        return resp.json().get("results", [])

    def assign_job(self, job_id: int, assignee_id: int) -> None:
        resp = self.session.patch(
            f"{self.base_url}/api/jobs/{job_id}",
            params=self._params(),
            json={"assignee": assignee_id},
            timeout=15,
        )
        if resp.status_code >= 400:
            print(f"  [!] Khong the gan assignee cho job {job_id} ({resp.status_code}): {resp.text}")


def resolve_cvat_users(client: CvatClient, cfg: dict[str, Any], auto_yes: bool = False) -> dict[str, int | None]:
    print("\n=== TIM TAI KHOAN CVAT CUA 4 THANH VIEN ===")
    resolved: dict[str, int | None] = {}
    for m in cfg["members"]:
        q = m["cvat_username"] or m["student_id"] or short_name(m["full_name"])
        users = client.find_user(q)
        if not users and m["full_name"]:
            users = client.find_user(m["full_name"].split()[-1])
        uid = None
        if len(users) == 1:
            uid = users[0]["id"]
            m["cvat_username"] = users[0]["username"]
            print(f"  [OK] {m['full_name']} ({m['student_id']}) -> CVAT '{users[0]['username']}' (id={uid})")
        elif len(users) > 1:
            if auto_yes:
                exact = [u for u in users if u["username"].lower() == q.lower()]
                u = exact[0] if exact else users[0]
                uid = u["id"]
                m["cvat_username"] = u["username"]
                print(f"  [OK] {m['full_name']} -> tu chon CVAT '{u['username']}' (id={uid})")
            else:
                print(f"  Tim thay nhieu tai khoan cho {m['full_name']} ({m['student_id']}):")
                for i, u in enumerate(users, start=1):
                    print(f"    [{i}] username={u['username']} | {u.get('first_name','')} {u.get('last_name','')} (id={u['id']})")
                pick = input("  Chon so (Enter de bo qua): ").strip()
                if pick.isdigit() and 1 <= int(pick) <= len(users):
                    u = users[int(pick) - 1]
                    uid = u["id"]
                    m["cvat_username"] = u["username"]
        else:
            print(f"  [!] Khong tim thay user CVAT '{q}' cho {m['full_name']} (se tao task chua gan assignee).")
        resolved[m["slot"]] = uid
    TEAM_CONFIG_FILE.write_text(json.dumps(cfg, ensure_ascii=False, indent=2), encoding="utf-8")
    return resolved


def package_offline_zips(cfg: dict[str, Any], plan: list[dict[str, Any]]) -> None:
    out_dir = BASE_DIR / "cvat_jobs_personalized"
    out_dir.mkdir(parents=True, exist_ok=True)
    for item in plan:
        cdir = FRAMES_DIR / item["clip_id"]
        jpgs = sorted(cdir.glob("*.jpg"))
        if len(jpgs) != 20:
            raise FileNotFoundError(f"Clip {item['clip_id']} khong du 20 frame (hien co {len(jpgs)})")
        zpath = out_dir / f"{item['task_name']}.zip"
        with zipfile.ZipFile(zpath, "w", compression=zipfile.ZIP_STORED) as zf:
            for fp in jpgs:
                zf.write(fp, arcname=fp.name)
        item["zip_file"] = str(zpath.relative_to(BASE_DIR))
    write_assignment_markdown(cfg, plan, project_url="(Che do Offline - Keo tha .zip thu cong)")
    print(f"\n[OK] Da dong goi {len(plan)} file .zip theo Ho ten & Ma HV tai: {out_dir}")
    print(f"[OK] Xem bang phan cong tai: {ASSIGN_MD_FILE}")


def write_assignment_markdown(cfg: dict[str, Any], tasks: list[dict[str, Any]], project_url: str) -> None:
    lines = [
        f"# Bảng Phân Công CVAT — Nhóm `{cfg['team_code']}`",
        "",
        f"- **CVAT Project:** {project_url}",
        "",
        "## Danh sách thành viên",
        "| Họ và tên | Mã học viên | CVAT Username | Vai Round 1 | Vai Round 2 |",
        "| :--- | :---: | :--- | :--- | :--- |",
    ]
    for m in cfg["members"]:
        lines.append(
            f"| **{m['full_name']}** | `{m['student_id']}` | `{m['cvat_username'] or 'chua_gan'}` | {m['role_r1']} | {m['role_r2']} |"
        )
    lines += [
        "",
        "## Danh sách Task / Job CVAT",
        "| Round | Clip | Loại | Họ tên | Mã HV | Tên Task | Link Job / File ZIP |",
        "| :---: | :---: | :---: | :--- | :---: | :--- | :--- |",
    ]
    for t in tasks:
        target = t.get("job_url") or t.get("zip_file") or ""
        lines.append(
            f"| R{t['round']} | `{t['clip_id']}` | {t['subset']} | {t['full_name']} | `{t['student_id']}` | `{t['task_name']}` | {target} |"
        )
    ASSIGN_MD_FILE.write_text("\n".join(lines) + "\n", encoding="utf-8")


def filter_plan(plan: list[dict[str, Any]], only_member: str | None) -> list[dict[str, Any]]:
    if not only_member:
        return plan
    q = slugify_ascii(only_member)
    filtered = [
        item for item in plan
        if q in (
            slugify_ascii(item["member_slot"]),
            slugify_ascii(item["student_id"]),
            short_name(item["full_name"]),
            slugify_ascii(item["full_name"]),
        )
        or q in slugify_ascii(item["full_name"])
    ]
    if not filtered:
        raise ValueError(f"Khong tim thay thanh vien khop '{only_member}'.")
    return filtered


def run_online_assign(
    cfg: dict[str, Any],
    round_num: int,
    only_member: str | None = None,
    cvat_url_arg: str | None = None,
    org_arg: str | None = None,
    username_arg: str | None = None,
    password_arg: str | None = None,
    auto_yes: bool = False,
    sync_labels: bool = False,
) -> None:
    if not LABELS_FILE.exists():
        raise FileNotFoundError(f"Khong tim thay file nhan {LABELS_FILE}")
    labels = json.loads(LABELS_FILE.read_text(encoding="utf-8"))

    existing_manifest: dict[str, Any] = {}
    if MANIFEST_FILE.exists():
        existing_manifest = json.loads(MANIFEST_FILE.read_text(encoding="utf-8"))

    print("\n=== KET NOI CVAT SERVER ===")
    default_url = existing_manifest.get("cvat_url", "http://localhost:8080")
    cvat_url = cvat_url_arg or os.environ.get("CVAT_URL") or (default_url if auto_yes else prompt_default("URL CVAT", default_url))
    org = org_arg if org_arg is not None else (os.environ.get("CVAT_ORG", "") if auto_yes else prompt_default("Ten Organization tren CVAT (Enter neu dung ca nhan)", existing_manifest.get("org", "")))
    username = username_arg or os.environ.get("CVAT_USERNAME") or prompt_default("Username CVAT", existing_manifest.get("admin_username", ""))
    password = password_arg or os.environ.get("CVAT_PASSWORD") or getpass.getpass("Password CVAT (khong hien thi khi go): ")

    client = CvatClient(cvat_url, username, password, org=org)
    user_map = resolve_cvat_users(client, cfg, auto_yes=auto_yes)

    project_id = existing_manifest.get("project_id")
    if project_id and existing_manifest.get("cvat_url") == cvat_url.rstrip("/"):
        if not auto_yes:
            use_old = input(f"Dung lai Project ID={project_id} da tao truoc do? (Y/n): ").strip().lower()
            if use_old not in ("", "y", "yes"):
                project_id = None

    if not project_id:
        proj_name = f"AI20K_Day20_RoadSVM_{cfg['team_code']}"
        proj = client.create_project(proj_name, labels)
        project_id = proj["id"]
        print(f"[OK] Da tao CVAT Project '{proj_name}' (id={project_id})")
    elif sync_labels:
        client.sync_project_labels(project_id, labels)

    plan = filter_plan(build_job_plan(cfg, round_num), only_member)
    created_tasks = list(existing_manifest.get("tasks", []))

    print(f"\n=== TAO & UPLOAD {len(plan)} TASK/JOB ROUND {round_num} LEN CVAT ===")
    for idx, item in enumerate(plan, start=1):
        cdir = FRAMES_DIR / item["clip_id"]
        jpgs = sorted(cdir.glob("*.jpg"))
        if len(jpgs) != 20:
            raise FileNotFoundError(f"Clip {item['clip_id']} khong du 20 frame (co {len(jpgs)})")

        uid = user_map.get(item["member_slot"])
        print(f"[{idx:02d}/{len(plan):02d}] Tao task '{item['task_name']}' -> giao {item['full_name']} ({item['student_id']})...")
        task = client.create_task(item["task_name"], project_id=project_id, subset=item["subset"], assignee_id=uid)
        task_id = task["id"]
        client.upload_frames_to_task(task_id, jpgs)

        jobs = client.get_task_jobs(task_id)
        job_id = jobs[0]["id"] if jobs else None
        if job_id and uid is not None:
            client.assign_job(job_id, uid)

        job_url = f"{client.base_url}/tasks/{task_id}/jobs/{job_id}" if job_id else f"{client.base_url}/tasks/{task_id}"
        item["task_id"] = task_id
        item["job_id"] = job_id
        item["assignee_id"] = uid
        item["job_url"] = job_url
        created_tasks.append(item)
        print(f"    [OK] Xong! Link Job: {job_url}")

    manifest = {
        "cvat_url": client.base_url,
        "org": org,
        "admin_username": username,
        "team_code": cfg["team_code"],
        "project_id": project_id,
        "project_url": f"{client.base_url}/projects/{project_id}",
        "members": cfg["members"],
        "tasks": created_tasks,
    }
    MANIFEST_FILE.write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
    write_assignment_markdown(cfg, created_tasks, project_url=manifest["project_url"])
    print(f"\n[HOAN TAT] Da luu manifest tai {MANIFEST_FILE}")
    print(f"[HOAN TAT] Bang link giao viec cho 4 thanh vien tai {ASSIGN_MD_FILE}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Tu dong chia 10 clip (200 frame) len CVAT theo Ho ten & Ma HV.")
    parser.add_argument("--round", type=int, choices=[1, 2], default=1, help="Chon Round 1 (12 job chuan HTML) hoac Round 2 (4 job doi vai).")
    parser.add_argument("--only-member", type=str, default=None, help="Chi tao job cho 1 thanh vien (VD: duy, nhatanh, cuong, hung hoac m1..m4).")
    parser.add_argument("--url", type=str, default=None, help="URL CVAT (mac dinh http://localhost:8080).")
    parser.add_argument("--org", type=str, default=None, help="Ten Organization CVAT.")
    parser.add_argument("--username", type=str, default=None, help="Username CVAT.")
    parser.add_argument("--password", type=str, default=None, help="Password CVAT (hoac dung bien moi truong CVAT_PASSWORD).")
    parser.add_argument("--yes", action="store_true", help="Chay tu dong khong hoi xac nhan.")
    parser.add_argument("--sync-labels", action="store_true", help="Dong bo lai nhan Project hien co theo cvat_labels_road_v0.json.")
    parser.add_argument("--offline", action="store_true", help="Chi dong goi .zip theo Ma HV & xuat bang phan cong, khong goi API.")
    parser.add_argument("--reconfigure", action="store_true", help="Nhap lai Ho ten, Ma HV va CVAT username cua 4 thanh vien.")
    args = parser.parse_args()

    if args.yes and not TEAM_CONFIG_FILE.exists():
        # Khoi tao nhanh team_config mac dinh de chay khong can prompt
        members = []
        for idx, dm in enumerate(DEFAULT_MEMBERS, start=1):
            e = dict(dm)
            e["student_id"] = e["student_id"] or f"HV0{idx}"
            e["short_tag"] = f"{e['student_id']}_{short_name(e['full_name'])}"
            members.append(e)
        cfg = {"team_code": "team01", "members": members}
        TEAM_CONFIG_FILE.write_text(json.dumps(cfg, ensure_ascii=False, indent=2), encoding="utf-8")
    elif args.yes and TEAM_CONFIG_FILE.exists():
        cfg = json.loads(TEAM_CONFIG_FILE.read_text(encoding="utf-8"))
    else:
        cfg = load_or_input_team_config(reconfigure=args.reconfigure)

    if args.offline:
        plan = filter_plan(build_job_plan(cfg, args.round), args.only_member)
        package_offline_zips(cfg, plan)
    else:
        run_online_assign(
            cfg,
            args.round,
            only_member=args.only_member,
            cvat_url_arg=args.url,
            org_arg=args.org,
            username_arg=args.username,
            password_arg=args.password,
            auto_yes=args.yes,
            sync_labels=args.sync_labels,
        )


if __name__ == "__main__":
    main()
