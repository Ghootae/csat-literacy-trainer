# CLI-uncommitted-sort — 남은 미커밋 파일을 작업 단위로 나눠 커밋 (2026-12-11 저녁, 웹 작성)

근거: docs/handoffs/UNCOMMITTED-2026-12-11.md. API 비용 없음(테스트만 돌림).
10월 실험 폴더 대량 파일(약 4,300개, 1GB 안팎)과 EBS PDF는 **이번에 건드리지 않는다**(Ghootae 결정 대기).

```
[지시] 미커밋 파일을 작업 단위로 나눠 커밋·푸시한다. API 호출 없음.
git checkout / stash / restore / reset --hard / clean 금지. 파일을 지우거나 되돌리지 않는다.
매 커밋 전: 무대에 오른 파일 중 5MB 넘는 것이 있으면 그 커밋을 멈추고 보고. git diff --cached 에서 실제 키(sk-…, AIza…, …_API_KEY=값)가 보이면 멈추고 보고.

0. 브랜치 experiment/problem-solving-mvp 확인. 실행 중인 adv.py·run.py·vite·playwright 가 없는지 확인.

1. .gitignore 보강 (커밋 ①)
   덧붙일 줄: packages/app/dist-client/  ,  test-results/  ,  packages/app/test-results/  ,  /node
   메시지: "chore: 빌드 결과·테스트 결과 무시"

2. 쌍둥이 생성 작업 (커밋 ②)
   git add: docs/experiments/set-pattern-2026-11-18/  docs/handoffs/strategy/  docs/handoffs/ROADMAP-generation.md  docs/handoffs/WORKING-RULES.md  docs/handoffs/TEMPLATE.md  docs/handoffs/CLI-uncommitted-inventory.md  docs/handoffs/CLI-uncommitted-sort.md  docs/handoffs/UNCOMMITTED-2026-12-11.md
   - set-pattern 폴더 안에서 PDF·docx·zip 이 무대에 오르면 목록만 보고하고 무대에서 내린다.
   메시지: "twin-gen: jt 실험 누락 파일·판정 기록(H16·압전 11 통과 가능)·작업 규칙 문서"

3. 오답 카드 화면 작업 (커밋 ③, 테스트 통과할 때만)
   - 대상: packages/app/ 아래 수정 17개(빌드 결과·test-results 는 1단계로 무시됨).
   - 단위 테스트: packages/app 에서 wrong-card-view.test.ts, controller.test.ts, http.test.ts 를 돌린다(프로젝트에 맞는 명령, 예: npx vitest run <파일>). e2e(diagnostic-wrong-card-answer-button.spec.ts)는 서버가 필요하면 건너뛰고 "건너뜀"이라고 보고.
   - 하나라도 실패하면 이 커밋을 하지 않고 실패 출력 끝 30줄을 보고(코드를 고치지 않는다).
   - 통과하면 git add packages/app 하고 메시지: "diagnostic: 오답 카드 정답 해설 버튼 이어진 수정(11-26 작업)"

4. 작업 기록 (커밋 ④)
   - AGENTS.md 끝 절차대로 node scripts/validate-memory.mjs 를 돌린다. 실패하면 출력을 보고하고 이 커밋은 하지 않는다.
   - 통과하면 git add AGENTS.md memory/ 하고 메시지: "memory: 11~12월 작업 상태·체크포인트"

5. 정책·인계 문서 (커밋 ⑤)
   - git add: docs/*.md (맨 위 docs 폴더의 .md 만), docs/handoffs/ 아래 나머지(.md·.png·.html), docs/review/ docs/reports/ (있으면)
   - 빼기: docs/ 맨 위의 PDF(EBS 자료), docs/experiments/ 의 10월 폴더들(이번엔 안 건드림).
   메시지: "docs: 문단·학생 상태·문항 정책 문서와 인계서"

6. git push origin experiment/problem-solving-mvp (실패하면 몇 초 쉬고 최대 4번, 거절되면 강제로 밀지 말고 보고)

7. 보고(쉬운 말): 커밋마다 해시·파일 수, 건너뛴 커밋과 까닭, 테스트 결과, 남은 미커밋 묶음(10월 실험 폴더·PDF 등) 파일 수와 용량.
```

## 쉬운 설명
- **무엇을:** 남은 파일을 작업별로 다섯 번 나눠 커밋해요. 무시 목록 보강, 쌍둥이 생성, 오답 카드 화면 코드, 작업 기록, 정책·인계 문서 순서예요.
- **어떻게:** 코드는 테스트가 통과할 때만 넣어요. 작업 기록은 저장소 규칙대로 검사 스크립트를 돌린 뒤에 넣어요. 큰 파일과 키는 매번 검사해요.
- **왜:** 작업 단위로 나눠야 나중에 하나만 되돌리기 쉬워요.
- **안 하는 것:** 10월 실험 폴더(약 1GB)와 EBS PDF는 따로 정하기 전까지 그대로 둬요.
- **비용:** API 비용 없음.
