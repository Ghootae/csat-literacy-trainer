#!/bin/zsh
# jt5b 3단계 codex 점검을 한 번에 한 세션씩 차례로 실행(저장소 루트에서)
cd /Users/mac/Projects/csat-literacy-problem-solving-mvp; O=docs/experiments/set-pattern-2026-11-18/jt5b
python3 $O/check.py X rewrite.md check.md solve2 && python3 $O/calc.py X rewrite.md '' && python3 $O/struct.py X rewrite.md '' && python3 $O/read-check.py new && python3 $O/read-check.py src && echo ALLDONE
