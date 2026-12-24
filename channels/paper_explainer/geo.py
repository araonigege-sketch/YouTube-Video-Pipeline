"""Projected map paths via d3-geo + world-atlas (50m), cached per spec. See geo.cjs for the spec fields."""
from __future__ import annotations

import hashlib
import json
import subprocess
from pathlib import Path

HERE = Path(__file__).resolve().parent
DRAWN: set = set()      # the maps this film drew (compose.check: an episode without maps is off-brand)


def project(spec: dict) -> dict:
    key = hashlib.sha1(json.dumps(spec, sort_keys=True).encode()).hexdigest()[:12]
    DRAWN.add(key)
    cache = HERE / "cache" / f"geo_{key}.json"
    if cache.exists():
        return json.loads(cache.read_text())
    out = subprocess.run(["node", str(HERE / "geo.cjs"), json.dumps(spec)], capture_output=True, text=True, check=True).stdout
    cache.parent.mkdir(exist_ok=True)
    cache.write_text(out)
    return json.loads(out)
