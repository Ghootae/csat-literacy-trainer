# 인계서: jt16 결과부터 (2026-12-08 저녁 7시 50분)

새 스레드는 jt16(통째로 다시 쓰기를 API로, 통과 판 8개) 결과 보기부터 시작한다. Ghootae가 12-08 저녁 7시 50분 CLI 실행 시작.

## 지금까지 정한 것 (12-08)
- 고치기 방식 = V5 §15-C: 세 번 읽기(QR2) → 같은 곳 두 번 이상 핵심만 → 전체 의도(QI-g) → 통째로 다시 쓰기(QW-g) → 다시 평가(세 번 읽기 + 걸린 곳 판정 QJ + 블라인드 풀이 + 검산) → 최대 2회, 같은 곳이 남으면 설계로.
- 반복 핵심이 지문에 있으면 그 문단도 다시 쓴다.
- 선지 판정을 미리 알려 주는 듯한 요건·예외 문장은 고치지 않고 기록만(원본도 같은 꼴, `jt15/whole-intent-law/CHECK-originals-preview-sentences.md`).
- 원본도 2/3 핵심이 2~4곳 나옴 → 고쳐도 0이 안 되면 원본 기준선과 비교.

## 웹 하위 에이전트 시험 결과 (비교 기준)
- 의식 16 쌍둥이: 2회 + 선지 한 문장 → 0, 블라인드 ③. Ghootae 통과. `jt15/whole-intent/`, https://claude.ai/artifact/1cfbNZQ3h8euAUFGXDu11t
- 중복보험 쌍둥이(BL-v1 final-r2): 2회 → 0, 블라인드 ①, 검산 맞음, 지문 4·5문단 다시 씀. `jt15/whole-intent-law/`, https://claude.ai/artifact/8np6KJ8B2d83tsxsf86oXf

## jt16 결과 나오면
- `$SP/REPORT-jt16.md`, `$SP/READ-jt16-ghootae.md` 읽기.
- 판마다 0(또는 원본 기준선 이하)이 됐는지, 회차, 판 통과 다시 결과, 비용, 웹 결과와 같은지.
- 원본 왼쪽·쌍둥이 오른쪽 페이지, 각 문항 밑에 정답·경쟁 선지·해설. Ghootae 판정.
- 지시문 `CLI-jt16-whole-rewrite-api.md`, 절차 `PROCEDURE-twin-v5.md` §15-C와 [v5.5] 줄.
