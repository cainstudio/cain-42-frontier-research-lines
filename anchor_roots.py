#!/usr/bin/env python3
"""Print one SHA-256 digest over every bundle's seal and Merkle root (stdlib only).

Timestamp the digest with a third party so the seal order cannot be disputed, e.g.:
    python3 anchor_roots.py > ROOTS_DIGEST.txt
    pip install opentimestamps-client && ots stamp ROOTS_DIGEST.txt
Anyone can recompute the digest from INDEX.json and compare it with the stamped file.
"""
import hashlib
import json
import pathlib

index = json.loads((pathlib.Path(__file__).parent / "INDEX.json").read_text())
lines = sorted(f"{e['bundle']} {e['seal']} {e['sealed_merkle_root']}" for e in index)
body = "\n".join(lines) + "\n"
print(f"bundles={len(lines)}")
print(f"sha256={hashlib.sha256(body.encode()).hexdigest()}")
print(body, end="")
