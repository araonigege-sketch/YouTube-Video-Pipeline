"""Ep. 7: scenes live in one module per part; this file gathers them for the composer."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
for _m in ("sc1", "sc2", "sc3", "sc4", "sc5", "sc6", "sc7", "sc8", "sc9", "sc10"):
    try:
        _mod = __import__(_m)
    except ModuleNotFoundError as e:
        if e.name != _m:
            raise
        continue
    globals().update({k: v for k, v in vars(_mod).items() if not k.startswith("__")})
