#!/bin/zsh
# 사용: run_depth.sh Q01 1  (폴더, 회차). hb11/run_check.sh 복사: 프롬프트 파일 DEPTH-PROMPT.md, 결과 REPORT-depth-r$r.md, 임시 접두어 cat4 만 바꿈.
H=$(cd $(dirname $0) && pwd); F=$1; r=$2
T=$(mktemp -d /tmp/cat4$F-r$r.XXXX); cp $H/$F/CHECK.md $T/
(cd $T && codex exec -m gpt-6.1-sol -s read-only --skip-git-repo-check --ephemeral -C $T -o $T/answer.md - < $H/$F/DEPTH-PROMPT.md > $T/log.txt 2>&1; echo "$F r$r exit=$?"; cp $T/answer.md $H/$F/REPORT-depth-r$r.md)
