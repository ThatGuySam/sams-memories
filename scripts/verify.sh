#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
python3 -B -m unittest -v test_memory
python3 -B memory.py --example check
python3 -B memory.py --example find pickup --scope home
