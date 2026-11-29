"""Shim module for legacy start command compatibility.

Railway's service startCommand (`python -m backend.app.scripts.ingest_data && uvicorn ...`)
bypasses `scripts/railway_start.py`, so running startup snapshot sync here ensures every fresh
container deploy installs the latest `data-snapshot` before Uvicorn binds the port.
"""

import os
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

from scripts.railway_start import ensure_data_dirs, startup_sync


def main() -> int:
    os.chdir(ROOT)
    ensure_data_dirs()
    startup_sync()
    return 0


if __name__ == "__main__":
    sys.exit(main())
