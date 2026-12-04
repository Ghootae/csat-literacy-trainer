#!/bin/zsh
# jt7 10~11단계: 판 run.py 가 끝나면(끝) 코드 점검 → 검사 R(새) → 검사 R(원본). 사용: post.sh <판>
cd /Users/mac/Projects/csat-literacy-problem-solving-mvp; J=docs/experiments/set-pattern-2026-11-18/jt7; P=$1
until grep -q '끝\|멈춤' $J/$P/run.log; do sleep 15; done
grep -q '멈춤' $J/$P/run.log && { echo "$P STOP" ; exit 1; }
python3 $J/code-check.py $P > $J/$P/code-check.log 2>&1
python3 $J/read-check.py $P new > $J/$P/R-new.log 2>&1
python3 $J/read-check.py $P orig > $J/$P/R-orig.log 2>&1
echo "$P POSTDONE"
