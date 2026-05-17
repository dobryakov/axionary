#!/usr/bin/env python3
"""Deterministic helpers for the inbox-actionizer skill.

Two subcommands:

  claim --root DIR
      Pick ONE random file from <root>/inputs, move it to <root>/processed
      (de-duplicating the name if needed), and print a JSON object:
          {"original_name": ..., "processed_path": ..., "is_text": bool}

  slot --root DIR --vector "billing"
      Ensure <root>/state/<slug> exists and print the next sequential,
      zero-padded ordinal to use as the filename prefix, plus the slug:
          {"slug": "billing", "dir": ".../state/billing", "next_id": "0007"}

The numbering scans existing "<NNNN>-..." files in the target directory and
returns max+1, so runs stay monotonic even if files were added by hand.
"""
import argparse
import json
import os
import random
import re
import sys

TEXT_EXTS = {
    ".txt", ".md", ".markdown", ".rst", ".csv", ".tsv", ".json", ".yaml",
    ".yml", ".log", ".html", ".htm", ".xml", ".eml", ".org", ".text",
}


def slugify(value: str) -> str:
    value = value.strip().lower()
    value = re.sub(r"[^a-z0-9]+", "-", value)
    return value.strip("-") or "untagged"


def cmd_claim(root: str) -> dict:
    inputs = os.path.join(root, "inputs")
    processed = os.path.join(root, "processed")
    os.makedirs(processed, exist_ok=True)
    candidates = [
        f for f in os.listdir(inputs)
        if os.path.isfile(os.path.join(inputs, f)) and not f.startswith(".")
    ]
    if not candidates:
        raise SystemExit(json.dumps({"error": "no files in inputs/"}))
    chosen = random.choice(candidates)
    src = os.path.join(inputs, chosen)
    dst = os.path.join(processed, chosen)
    if os.path.exists(dst):
        stem, ext = os.path.splitext(chosen)
        i = 1
        while os.path.exists(dst):
            dst = os.path.join(processed, f"{stem}-{i}{ext}")
            i += 1
    os.replace(src, dst)
    ext = os.path.splitext(dst)[1].lower()
    return {
        "original_name": chosen,
        "processed_path": dst,
        "is_text": ext in TEXT_EXTS or ext == "",
        "remaining_inputs": len(candidates) - 1,
    }


def cmd_slot(root: str, vector: str) -> dict:
    slug = slugify(vector)
    target = os.path.join(root, "state", slug)
    os.makedirs(target, exist_ok=True)
    max_id = 0
    for name in os.listdir(target):
        m = re.match(r"(\d+)-", name)
        if m:
            max_id = max(max_id, int(m.group(1)))
    return {
        "slug": slug,
        "dir": target,
        "next_id": f"{max_id + 1:04d}",
    }


def main() -> None:
    p = argparse.ArgumentParser()
    sub = p.add_subparsers(dest="cmd", required=True)

    pc = sub.add_parser("claim")
    pc.add_argument("--root", default=os.getcwd())

    ps = sub.add_parser("slot")
    ps.add_argument("--root", default=os.getcwd())
    ps.add_argument("--vector", required=True)

    args = p.parse_args()
    if args.cmd == "claim":
        out = cmd_claim(args.root)
    else:
        out = cmd_slot(args.root, args.vector)
    json.dump(out, sys.stdout, ensure_ascii=False)
    sys.stdout.write("\n")


if __name__ == "__main__":
    main()
