#!/bin/zsh
# 사용: chain2.sh <판> : 쓰기 → 풀이 검사 → 구조 점검(draft) → 표현 수정 → 구조 점검(final)
cd /Users/mac/Projects/csat-literacy-problem-solving-mvp
J=docs/experiments/set-pattern-2026-11-18/jt4b
PAN=$1 STEP=w node $J/call.mjs || { echo "STOP $1 w"; exit 1; }
python3 $J/run_check.py $1 check || exit 1
python3 $J/struct.py $1 draft || exit 1
PAN=$1 STEP=f node $J/call.mjs || { echo "STOP $1 f"; exit 1; }
python3 $J/struct.py $1 final
