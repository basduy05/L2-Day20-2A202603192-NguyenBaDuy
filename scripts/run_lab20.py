#!/usr/bin/env python3
"""
Menu tuong tac 1 lenh duy nhat cho Nhom 4 nguoi (Lab Ngay 20 - Road/SVM).
Chay: python scripts/run_lab20.py
"""

import subprocess
import sys
from pathlib import Path

SCRIPTS_DIR = Path(__file__).resolve().parent


def run_script(script_name: str, extra_args: list[str]) -> None:
    cmd = [sys.executable, str(SCRIPTS_DIR / script_name), *extra_args]
    print(f"\n>>> Dang chay: {' '.join(cmd)}\n")
    subprocess.run(cmd, check=False)


def main() -> None:
    while True:
        print("\n" + "=" * 66)
        print("  LAB NGAY 20 · XUONG NHAN VIDEO ROAD/SVM — MENU TU DONG HOA CVAT")
        print("=" * 66)
        print("  [1] Nhap Ho ten + Ma HV & Tu dong tao Project + 12 Job Round 1 (chia deu 3 clip = 60f/nguoi)")
        print("  [2] Tao them 4 Job Round 2 (Doi vai & doi cheo overlap: Duy+NhatAnh sua c02, Cuong+Hung sua c01)")
        print("  [3] Che do Offline: Nhap Ho ten + Ma HV -> dong goi 12 file .zip (3 file/nguoi) de keo tha tay")
        print("  [4] Tu dong Tai nhan XML tu CVAT -> Kiem QC 2 -> Do IAA -> Gop 200 frame")
        print("  [5] Kiem QC 2 -> Do IAA -> Gop 200 frame (tu cac file XML co san trong cvat_export/)")
        print("  [0] Thoat")
        print("=" * 66)

        choice = input("Chon chuc nang (0-5): ").strip()
        if choice == "1":
            run_script("cvat_auto_assign.py", ["--round", "1"])
        elif choice == "2":
            run_script("cvat_auto_assign.py", ["--round", "2"])
        elif choice == "3":
            run_script("cvat_auto_assign.py", ["--round", "1", "--offline"])
        elif choice == "4":
            run_script("cvat_export_merge_check.py", ["--download"])
        elif choice == "5":
            run_script("cvat_export_merge_check.py", ["--local"])
        elif choice == "0":
            print("Tam biet! Chuc nhom dat 110/100 diem!")
            break
        else:
            print("Lua chon khong hop le, vui long chon 0-5.")


if __name__ == "__main__":
    main()
