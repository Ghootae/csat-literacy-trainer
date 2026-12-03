#!/bin/zsh
# 사용: chain2.sh <판> <S_NAME> : 쓰기 → 풀이 검사 → 표현 수정 → 마지막 풀이
cd /Users/mac/Projects/csat-literacy-problem-solving-mvp
J=docs/experiments/set-pattern-2026-11-18/jt2
PAN=$1 STEP=w S_NAME=$2 node $J/call.mjs || { echo "STOP $1 w"; exit 1; }
python3 $J/run_check.py $1 check || exit 1
PAN=$1 STEP=f node $J/call.mjs || { echo "STOP $1 f"; exit 1; }
python3 $J/run_check.py $1 final
