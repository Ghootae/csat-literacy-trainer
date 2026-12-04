#!/bin/zsh
# jt8 N16 판 실행(저장소 루트에서)
cd "$(git rev-parse --show-toplevel)"
python3 -u docs/experiments/set-pattern-2026-11-18/jt8/run.py N16 >> docs/experiments/set-pattern-2026-11-18/jt8/N16/run.log 2>&1
rc=$?; tail -n 4 docs/experiments/set-pattern-2026-11-18/jt8/N16/run.log; exit $rc
