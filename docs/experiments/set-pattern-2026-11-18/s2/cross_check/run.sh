#!/bin/zsh
H=$(cd $(dirname $0) && pwd)
for k in T C-old C-a C-b; do for r in 1 2; do
  T=$(mktemp -d "${TMPDIR:-/tmp}/cs2x$k$r.XXXX"); cp $H/$k/CHECK.md $T/
  (cd $T && codex exec -m gpt-6.1-sol -s read-only --skip-git-repo-check --ephemeral -C $T -o $T/answer.md - < $H/PROMPT.md > $T/log.txt 2>&1; echo "$k r$r exit=$?"; cp $T/answer.md $H/$k/REPORT-r$r.md) &
done; done
wait
