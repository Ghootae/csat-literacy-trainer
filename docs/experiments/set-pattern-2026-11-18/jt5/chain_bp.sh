#!/bin/zsh
# 1a: 설계도 쓰기(bp1) → 검토(bp2) → 수정(bp3). 형식 실패·오류면 멈춤.
cd /Users/mac/Projects/csat-literacy-problem-solving-mvp
for s in bp1 bp2 bp3; do PAN=bp-api STEP=$s node docs/experiments/set-pattern-2026-11-18/jt5/call.mjs || { echo "STOP bp-api $s rc=$?"; exit 1; }; done
