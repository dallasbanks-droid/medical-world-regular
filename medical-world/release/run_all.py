#!/usr/bin/env python3
"""Run every release check in order from this unpack: startup, citations, lineage, isolation, default graders, validation.

    python3 release/run_all.py"""
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
STEPS = ["startup.py", "check_citations.py", "check_lineage.py", "check_isolation.py", "check_graders.py", "validate.py"]
rc = 0
for s in STEPS:
    r = subprocess.run([sys.executable, str(HERE / s)])
    rc |= r.returncode
print("\nALL RELEASE CHECKS PASSED" if rc == 0 else "\nRELEASE CHECKS FAILED")
sys.exit(rc)
