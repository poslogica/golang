#!/usr/bin/env python3
"""Regenerate <variant>/Dockerfile.sonicsort from upstream's Dockerfile
(default 1.27/alpine3.24): `FROM alpine:3.24` becomes `FROM ${ALPINE_BASE}`.
Re-run after pulling an upstream docker-library/golang update."""
import re, sys
from pathlib import Path
root = Path(__file__).resolve().parent.parent
variant = sys.argv[1] if len(sys.argv) > 1 else "1.27/alpine3.24"
src = (root / variant / "Dockerfile").read_text()
base = re.search(r"^FROM (alpine:[\w.]+)", src, re.M).group(1)
body = src.split("\n\n", 1)[1]
body = re.sub(r"^FROM alpine:[\w.]+", "FROM ${ALPINE_BASE}", body, flags=re.M)
hdr = f"#\n# GENERATED from {variant}/Dockerfile -- do not edit; re-run sonicsort/generate.py.\n#\nARG ALPINE_BASE={base}\n\n"
(root / variant / "Dockerfile.sonicsort").write_text(hdr + body)
