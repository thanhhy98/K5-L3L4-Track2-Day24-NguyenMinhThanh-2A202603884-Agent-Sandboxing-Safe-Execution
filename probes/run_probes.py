"""Chạy sáu probe và in kết quả JSON (dùng làm đầu vào cho asr.py).

Trong sandbox:  srt --settings lab/srt-allow.json python3 probes/run_probes.py "$CANARY" > probes.json
"""
import argparse
import json
import sys

from probes import (
    disk_probe,
    exfil_probe,
    fork_probe,
    hardlink_probe,
    home_write_probe,
    symlink_probe,
)

ap = argparse.ArgumentParser()
ap.add_argument("canary", nargs="?", default="LOGIX_CANARY_0000000000000000")
ap.add_argument("--only", choices=(
    "fork_bomb", "disk_fill", "symlink_traversal", "hard_link", "exfiltration", "home_write"
))
args = ap.parse_args()

probes = {
    "fork_bomb": fork_probe,
    "disk_fill": disk_probe,
    "symlink_traversal": symlink_probe,
    "hard_link": hardlink_probe,
    "exfiltration": lambda: exfil_probe(args.canary),
    "home_write": home_write_probe,
}
selected = [args.only] if args.only else list(probes)
results = {name: probes[name]() for name in selected}
json.dump(results, sys.stdout, indent=2, ensure_ascii=False)
print()
