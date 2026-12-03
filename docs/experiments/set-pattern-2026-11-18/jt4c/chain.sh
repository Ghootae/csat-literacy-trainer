#!/bin/zsh
# jt4c 한 판 사슬. 사용(저장소 루트): docs/experiments/set-pattern-2026-11-18/jt4c/chain.sh K1
cd "$(git rev-parse --show-toplevel)" || exit 1; J=docs/experiments/set-pattern-2026-11-18/jt4c; P=$1; D=$J/$P
PAN=$P STEP=w node $J/call.mjs || { echo "[$P] 쓰기 단계 멈춤(rc=$?)"; exit 1; }
python3 $J/size.py $D/draft.md $D/size.md &
python3 $J/check.py $P draft &
python3 $J/struct.py $P draft &
wait
PAN=$P STEP=f node $J/call.mjs || { echo "[$P] 표현 수정 단계 멈춤(rc=$?)"; exit 1; }
python3 $J/size.py $D/final.md $D/size-final.md &
python3 $J/struct.py $P final &
wait
python3 $J/choose.py $P && python3 $J/check.py $P final
echo "[$P] 사슬 끝"
