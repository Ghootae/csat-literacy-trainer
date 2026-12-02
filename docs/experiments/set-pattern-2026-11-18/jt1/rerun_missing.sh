#!/bin/zsh
# 빈 회차만 다시 돌린다(run_eval.sh 와 같은 명령). 사용: rerun_missing.sh <폴더> (예: r1/J08)
H=$(cd $1 && pwd); K=$(basename $H); P=$(dirname $H | xargs basename)
for r in 1 2; do for i in 1 2 3 4; do
  [ -s $H/REPORT-eval-r$r-$i.md ] && continue
  T=$(mktemp -d /tmp/jt1${K}r$r$i.XXXX); cp $H/BLIND.md $T/
  (cd $T && codex exec -m gpt-6.1-sol -s read-only --skip-git-repo-check --ephemeral -C $T -o $T/answer.md - < $H/CODEX-PROMPT.md > $T/log.txt 2>&1; echo "$K r$r-$i exit=$?"; cp $T/answer.md $H/REPORT-eval-r$r-$i.md) &
done; done
wait
