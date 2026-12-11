# CLI-commit-cycle-v1 — 싸이클 실험(jt23~jt24)과 싸이클 v1 절차 커밋·푸시 (2026-12-11 저녁, 웹 작성)

API 비용 없음. 커밋·푸시만 한다.

```
[지시] 쌍둥이 싸이클 실험(jt23~jt24) 결과와 굳힌 싸이클 v1 스크립트·절차 문서를 커밋하고 푸시한다. API 호출 없음.

0. 전제 확인(어긋나면 멈추고 보고)
   - 현재 브랜치가 experiment/problem-solving-mvp 인지 확인한다(git branch --show-current). 아니면 멈추고 보고.
   - git checkout / stash / restore / reset 을 쓰지 않는다. 파일 내용을 되돌리지 않는다.
   - 아래가 있어야 한다:
     grep -c "판단자 평균이 낮음" docs/experiments/set-pattern-2026-11-18/cycle/adv.py      # 1 이상
     grep -c "넣지 않기로 한 것" docs/handoffs/strategy/twin-gen/PROCEDURE-cycle-v1.md      # 1
     grep -c "12-11 오후 6시" docs/handoffs/ROADMAP-generation.md                         # 1
   - 실행 중인 adv.py·run.py 가 없는지 본다(pgrep -fl "adv.py|run.py"). 있으면 멈추고 보고.

1. 넣을 것(이 경로만 git add):
   - docs/experiments/set-pattern-2026-11-18/jt23 jt23b jt23c jt23d jt23e jt24 cycle
   - docs/experiments/set-pattern-2026-11-18/REPORT-jt24.md
   - docs/handoffs/strategy/twin-gen/   (CLI·PROCEDURE·VERDICT·COMPARE·인계서·jt23~jt24 사본)
   - docs/handoffs/ROADMAP-generation.md
   빼는 것(git add 뒤 git reset -q -- <경로> 로 무대에서만 내림, 파일은 그대로): .omc/ 폴더, __pycache__/, *.pyc, cost-reserved.json, ledger.lockdir, codex.lock, mock/ 폴더, .env 와 키가 든 파일.
   - 무대에 오른 파일 중 5MB 넘는 것이 있으면 목록을 보여 주고 멈춘다.
   - 무대에 오른 파일에서 키 문자열을 찾는다: git diff --cached | grep -E "sk-[A-Za-z0-9]{20}|AIza[0-9A-Za-z_-]{30}|ANTHROPIC_API_KEY=|OPENAI_API_KEY=" → 하나라도 나오면 멈추고 보고.

2. 커밋 메시지(요지):
   twin-gen: 싸이클 실험 jt23~jt24 결과 + 싸이클 v1 절차 고정
   - jt23~jt23d: 비판→수정→판단 싸이클(과학 S12·사회 L12 통과)
   - jt23e: 인문 H16 4바퀴(3바퀴 판 최선, 쓸 만함), 비판자 잘림 수리
   - jt24: 과학 실험 압전 11 1차 생성+싸이클(문항 원본 근접)
   - cycle/: 공통 스크립트 + 사례 파일(H16, S11), 규칙 = 판단자 a·b 늘 둘 다, 판단자 평균으로 되돌림
   - PROCEDURE-cycle-v1.md, 로드맵 갱신

3. git push origin experiment/problem-solving-mvp
   - 네트워크 실패면 몇 초 쉬고 최대 4번 다시. 거절되면(원격에 새 커밋) 강제로 밀지 말고 보고.

4. 보고(쉬운 말): 커밋 해시, 넣은 파일 수, 뺀 파일 종류, 푸시 결과. git status 에 남은 미커밋 파일이 있으면 위 경로 밖의 것만 목록으로.
```

## 쉬운 설명
- **무엇을:** 어제부터 쌓인 싸이클 실험 결과와 오늘 굳힌 공통 스크립트·절차 문서를 GitHub에 저장해요.
- **어떻게:** 정해진 폴더만 골라 넣고, 비용 예약·잠금 파일·가짜 시험 폴더처럼 실행 중에 생긴 찌꺼기는 빼요. API 키가 섞이지 않았는지도 검사해요.
- **왜:** 절차가 하나 굳은 지점이라, 다음 실험이 이 상태에서 시작하도록 기록을 남겨 두는 거예요.
- **비용:** API 비용 없음.
