#!/usr/bin/env python3
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "skills/sakura-dev/scripts"))
from project_check import main

if __name__ == "__main__":
    sys.exit(main(packages=True))
