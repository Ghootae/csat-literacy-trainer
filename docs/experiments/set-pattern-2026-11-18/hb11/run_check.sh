#!/bin/zsh
# 사용: run_check.sh Q01 1  (폴더, 회차). 새 임시 폴더에 CHECK.md 만 복사, 판정 모델 codex gpt-6.1-sol.
H=$(cd $(dirname $0) && pwd); F=$1; r=$2
T=$(mktemp -d /tmp/hb11$F-r$r.XXXX); cp $H/$F/CHECK.md $T/
(cd $T && codex exec -m gpt-6.1-sol -s read-only --skip-git-repo-check --ephemeral -C $T -o $T/answer.md - < $H/$F/CHECK-PROMPT.md > $T/log.txt 2>&1; echo "$F r$r exit=$?"; cp $T/answer.md $H/$F/REPORT-check-r$r.md)
