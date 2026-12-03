#!/bin/zsh
# 429(요청 한도)로 빈 회차만 최대 3개씩 병렬, 회차당 최대 4번 재시도. run_eval.sh 와 같은 명령.
B=$(cd $(dirname $0) && pwd)/blind
one(){ q=$1; r=$2; i=$3; H=$B/$q
  for t in 1 2 3 4; do
    [ -s $H/REPORT-eval-r$r-$i.md ] && return
    T=$(mktemp -d /tmp/jt4b$q-r$r$i.XXXX); cp $H/BLIND.md $T/
    (cd $T && codex exec -m gpt-6.1-sol -s read-only --skip-git-repo-check --ephemeral -C $T -o $T/answer.md - < $H/CODEX-PROMPT.md > $T/log.txt 2>&1)
    [ -s $T/answer.md ] && cp $T/answer.md $H/REPORT-eval-r$r-$i.md && echo "$q r$r-$i ok(시도 $t)" && return
    sleep $((20*t))
  done; echo "$q r$r-$i 실패"; }
jobs=()
for q in Q01 Q02 Q03 Q04 Q05; do for r in 1 2; do for i in 1 2 3 4; do [ -s $B/$q/REPORT-eval-r$r-$i.md ] || jobs+=("$q $r $i"); done; done; done
echo "빈 회차 ${#jobs}"
for j in $jobs; do
  while [ $(jobs -r | wc -l) -ge 3 ]; do sleep 3; done
  one ${=j} &
done
wait
