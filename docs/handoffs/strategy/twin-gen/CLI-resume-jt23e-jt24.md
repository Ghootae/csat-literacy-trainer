# CLI-resume-jt23e-jt24 — 전원 꺼져 끊긴 두 실행 이어 돌리기 (2026-12-11 새벽, 웹)

## 끊긴 자리 (웹이 Mac 폴더로 확인, 00:37 무렵 끊김)
- **jt23e(인문 H16 싸이클 다시 돌리기):** 시작 점검·원본 기준선(저장된 답 재사용)까지 끝. 1바퀴 비판(소넷) 호출 도중 끊김 → `cs/r1-crit.md`·`.cut.md` 없음, 장부는 $0.80 그대로. `cost-reserved.json`에 끊긴 호출의 예약 $0.15가 남아 있음(치워야 함).
- **jt24(과학 실험 압전 11):** 1단계(PICKS.md)·2단계 스크립트 복사·고치기(CHANGES-from-jt21.md)·원본 파일(S11/ORIG.txt, orig-sheet.md)까지 끝. 1차 생성 유료 호출은 시작 전(장부 없음, S11-v1 폴더 없음). `codex.lock` 빈 파일이 남아 있음.

## 추정 비용
- jt23e: 남은 바퀴 약 $1.5~2.4(장부 합계 상한 $5 그대로, 이미 $0.80).
- jt24: 처음 계획 그대로 약 $5.5(1차 $5 + 싸이클 $4 상한, 합 $9). 아직 쓴 돈 없음.
- 끊긴 소넷 호출 하나는 장부에 없지만 청구됐을 수 있음(많아야 약 $0.3).

```
[지시] 전원이 꺼져 끊긴 jt23e(H16 싸이클)와 jt24(압전 11 1차 생성 + 싸이클)를 이어 돌린다. 둘은 장부·폴더가 달라 한 세션에서 백그라운드로 동시에 돌린다(codex 는 잠금으로 하나씩).
이 지시문을 붙여 넣는 것이 아래 API·codex 실행의 승인이다. 커밋·푸시는 하지 않는다. checkout / stash / restore / reset 금지.

약어: SP = docs/experiments/set-pattern-2026-11-18, E = $SP/jt23e, OUT = $SP/jt24, CY = $OUT/cycle, TG = docs/handoffs/strategy/twin-gen

0. 전제 확인(하나라도 어긋나면 멈추고 보고)
   - grep -c "max_tokens: 64000" $E/call.mjs $CY/call.mjs  → 각 1
   - grep -c "returncode == 6" $E/adv.py $CY/adv.py         → 각 1
   - grep -c "jt24 싸이클" $CY/adv.py                       → 1 이상
   - 있어야 함: $E/calib/start.json, $E/cs/base.md, $E/first-run/, $OUT/PICKS.md, $OUT/CHANGES-from-jt21.md, $OUT/S11/ORIG.txt, $OUT/S11/orig-sheet.md
   - pgrep -fl "adv.py|run.py|codex" 로 옛 실행이 남아 있지 않은지 본다(남아 있으면 멈추고 보고).
   - caffeinate -dimsu 를 백그라운드로 켠다.

1. jt23e 정리 후 재개
   - echo '{}' > $E/cost-reserved.json   (끊긴 호출의 예약 치움)
   - mv $E/run.out $E/first-run/run-cut2.out; rm -f $E/run.log $E/cs/path.txt
   - cs/r1-crit-prompt.md 는 둬도 된다(다시 만들어짐). 가짜 시험은 이미 통과했으니 건너뛴다.
   - 백그라운드: python3 -u $E/adv.py > $E/run.out 2>&1
   - 끝나면 jt23e 는 CLI-jt23e-rerun.md 4단계대로 보고할 내용을 모은다.

2. jt24 재개 (CLI-jt24-science-experiment.md 를 읽고, 그 코드 블록의 1단계와 2단계의 '복사·고치기'는 이미 끝났으니 다시 하지 않는다)
   - $OUT/cost-ledger.jsonl 이 없고 $OUT/S11-v1/ 이 없음을 확인한다. 있으면 장부 합계와 폴더 내용을 보고하고 멈춘다.
   - $OUT/S11/orig-sheet.md 의 '## 정답' 아래 첫 번호가 ② 인지 확인한다.
   - 남은 빈 잠금 $OUT/codex.lock 은 codex 프로세스가 없으면 지운다. $OUT/S11/orig.log(빈 파일)도 지운다.
   - 그다음 CLI-jt24 2단계의 "이어서 J21CLI 2단계와 같이: 원본 무료 점검 → 설계도 + bshape → 판 만들기" 부터 끝까지, 이어서 3단계(가짜 시험 → 본 실행), 4단계(보고서), 5단계(보고)를 그대로 한다. 백그라운드로 돌리고 로그를 남긴다.
   - 상한은 그대로: 1차 장부 CAP=5, STOP_AT=4.8, PANCAP=5 / 싸이클 장부 상한 $4.

3. 둘이 모두 끝나면 한 번에 보고(쉬운 말, 판단·해석은 하지 않음):
   - jt23e: REPORT-jt23e.md 경로, 바퀴별 한 줄(path.txt), 끝 점수, 정답 유지, 실제 비용(장부 합계), 잘림(.cut.md)이 또 났는지.
   - jt24: CLI-jt24 5단계 보고 그대로.
   - 끊긴 자리에서 이어졌는지(jt23e 는 시작 점검·기준선을 새로 부르지 않았는지 = 장부에 calib·base 새 줄이 없는지).
   - 결과 파일은 $TG/jt23e/ (REPORT·run.out·cs/·score/·장부) 와 $TG/jt24/ 아래 같은 이름으로 복사. 커밋하지 않는다.
```

## 쉬운 설명
- **무엇을:** 끊긴 두 실행을 끊긴 자리부터 이어 돌려요. H16은 1바퀴 비판부터, 압전은 1차 생성의 첫 유료 단계부터 시작해요.
- **어떻게:** 끊기면서 남은 찌꺼기(H16 비용 예약, 압전 잠금 파일)를 먼저 치우고, 둘을 한 세션에서 동시에 돌려요. 이미 끝난 부분은 저장된 파일을 다시 써서 돈이 들지 않아요.
- **왜:** 처음부터 다시 돌리면 H16의 시작 점검($0.8)을 또 쓰게 되고, 압전의 복사·고치기 단계에서 같은 파일이 두 번 바뀔 수 있어요.
- **비용:** H16 약 $1.5~2.4, 압전 약 $5.5(상한 $9), 합계 약 $7~8.
