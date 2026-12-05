#!/bin/sh
cd "$(git -C "$(dirname "$0")" rev-parse --show-toplevel)"
python3 -u docs/experiments/set-pattern-2026-11-18/jt10/run_rw.py GS12 >> docs/experiments/set-pattern-2026-11-18/jt10/GS12/run.log 2>&1
rc=$?; tail -4 docs/experiments/set-pattern-2026-11-18/jt10/GS12/run.log | cut -c1-300; exit $rc
