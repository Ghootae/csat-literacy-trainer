#!/bin/zsh
# 사용: chain1.sh <판> : 개요 → 검토 → 개요 수정 (형식 실패·오류면 멈춤)
cd /Users/mac/Projects/csat-literacy-problem-solving-mvp
for s in ${=2:-o r o2}; do PAN=$1 STEP=$s node docs/experiments/set-pattern-2026-11-18/jt4b/call.mjs || { echo "STOP $1 $s rc=$?"; exit 1; }; done
