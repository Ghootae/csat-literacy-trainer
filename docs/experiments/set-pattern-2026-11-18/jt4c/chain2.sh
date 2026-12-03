#!/bin/zsh
# jt4c 재개: codex 429 로 비었던 초안 단계 검사를 다시 하고(쓰기 결과 draft.md 는 그대로) 표현 수정 이후를 진행. 사용: chain2.sh K1|K2 [size]
cd "$(git rev-parse --show-toplevel)" || exit 1; J=docs/experiments/set-pattern-2026-11-18/jt4c; P=$1; D=$J/$P
[ "$2" = size ] && python3 $J/size.py $D/draft.md $D/size.md &
python3 $J/check.py $P draft &
python3 $J/struct.py $P draft &
wait
PAN=$P STEP=f node $J/call.mjs || { echo "[$P] 표현 수정 단계 멈춤(rc=$?)"; exit 1; }
python3 $J/size.py $D/final.md $D/size-final.md &
python3 $J/struct.py $P final &
wait
python3 $J/choose.py $P && python3 $J/check.py $P final
echo "[$P] 재개 사슬 끝"
