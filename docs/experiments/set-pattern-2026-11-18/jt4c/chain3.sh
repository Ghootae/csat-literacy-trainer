#!/bin/zsh
# jt4c 재개 2: 초안 단계 검사가 모두 채워진 뒤 표현 수정(f)·그 뒤 검사. codex 는 한 번에 한 세션씩(429 피함). 사용: chain3.sh K1 K2
cd "$(git rev-parse --show-toplevel)" || exit 1; J=docs/experiments/set-pattern-2026-11-18/jt4c
for P in "$@"; do ( PAN=$P STEP=f node $J/call.mjs || echo "[$P] 표현 수정 멈춤(rc=$?)" ) & done; wait
for P in "$@"; do D=$J/$P
  [ -s $D/final.md ] || continue
  python3 $J/size.py $D/final.md $D/size-final.md; python3 $J/struct.py $P final; python3 $J/choose.py $P && python3 $J/check.py $P final
done
echo "chain3 끝"
