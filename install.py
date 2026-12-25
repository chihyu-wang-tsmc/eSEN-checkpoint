"""核對 SHA-256，並把模型放進 fairchem 的快取，讓 fairchem 不必連線下載。

用法（在要跑 tsfinder 的 Linux / WSL 裡）：
    python3 install.py                 # 放到 ~/.cache/fairchem（或 $FAIRCHEM_CACHE_DIR）
    python3 install.py --cache 資料夾   # 放到別的快取資料夾
已經存在的檔案不會被覆蓋。
"""
import argparse
import hashlib
import os
import shutil
import sys
from pathlib import Path

REVISION = "86135c8d92d190418a2f2748aa0592f653b5a9e3"
FILES = {
    "checkpoints/esen_sm_conserving_all.pt":
        "01f63da2d071e39fc46a5f22f8369d0fc9de317ab2ef361a76603f5661238025",
    "references/iso_atom_elem_refs.yaml":
        "8d6b57a33c6a139f80cd706f253a030bd9d93cbfb1bbe33fba066e23b7e8c29e",
}


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def main():
    here = Path(__file__).resolve().parent
    default = os.environ.get("FAIRCHEM_CACHE_DIR") or Path.home() / ".cache" / "fairchem"
    ap = argparse.ArgumentParser(description="安裝 eSEN 模型到 fairchem 快取")
    ap.add_argument("--cache", type=Path, default=Path(default))
    root = ap.parse_args().cache.expanduser() / "models--facebook--OMol25"

    for name, digest in FILES.items():
        if not (here / name).is_file() or sha256(here / name) != digest:
            sys.exit(f"校驗不符或缺少檔案：{name}。請重新下載這個 repo。")
    for name, digest in FILES.items():
        target = root / "snapshots" / REVISION / name
        if target.exists():
            if sha256(target) != digest:
                sys.exit(f"已有內容不同的檔案，沒有覆蓋：{target}")
            print(f"已存在：{target}")
            continue
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(here / name, target)
        print(f"已安裝：{target}")
    ref = root / "refs" / "main"
    if not ref.exists():
        ref.parent.mkdir(parents=True, exist_ok=True)
        ref.write_text(REVISION)
    print("完成，SHA-256 相符。")


if __name__ == "__main__":
    main()
