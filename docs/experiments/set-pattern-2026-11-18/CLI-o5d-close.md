# CLI-o5d — 남은 칸 마무리: KX7 빼기 + 결정 기록 D-0241 + 진척표 (2026-11-28, 웹 작성)

- 근거: Ghootae 2026-11-28 21:44 KST 카드 "가능성 금지만 남기기"(KX6 유지, KX7 뺌, 칸 확정 기록 뒤 세트 조립 설계로).
- **추정 비용: 0원** (API 호출 없음, 파일 수정과 커밋만).

CLI에 붙여 넣을 한 줄:

```
docs/experiments/set-pattern-2026-11-18/CLI-o5d-close.md 를 읽고 코드 블록 안의 지시를 그대로 실행해
```

---

```
[지시] o5d 마무리. API 호출 없음. 아래 파일만 고친다.

약어: V5 = docs/experiments/deep-item-v5-2026-11-18, SP = docs/experiments/set-pattern-2026-11-18

0. 전제: git log 에 6bb5510a(o5c). $SP/D-0241-remaining-hard-cells.md 가 있다(웹이 넣음). 없으면 멈추고 보고.
   checkout / stash / restore / reset / force push 금지. 남의 미커밋 파일은 커밋에 넣지 않는다.

1. $V5/kind-experiment-v6.md
   - "KX7." 로 시작하는 문단과 그 바로 아래 "- 점검 질문: 정답 선지의 판정 과정을 두 줄로…" 줄을 지운다.
   - 둘째 줄 "v6.1 (2026-11-28): KX6·KX7 추가 (o5 실험 칸 결과, CLI-o5c)" 를
     "v6.1 (2026-11-28): KX6 추가 (o5 실험 칸 결과, CLI-o5c). KX7(정답 두 단계)은 시험 뒤 뺌(D-0241)." 로 바꾼다.
   - 확인: grep -c "KX7" 이 1(머리 줄 언급뿐), grep -c "KX6" 이 2 이상.

2. 결정 기록: $SP/D-0241-remaining-hard-cells.md 를 memory/decisions/D-0241-remaining-hard-cells.md 로 옮긴다(git mv 아님, 새 파일로 복사 뒤 $SP 쪽은 지운다). memory/DECISIONS.md 목록에 D-0240 줄과 같은 꼴로 한 줄 더한다: "D-0241 남은 어려운 칸 정리: 사회 관점·과학 실험 확정(KX6), 과학 그래프·표·사례는 세트에 씀".

3. $SP/PROGRESS-hard.md 맨 위 표에서 다섯 칸의 "진척 단계" 칸 맨 앞에 아래 문구를 굵게 더하고, 옛 내용은 "← " 뒤로 남긴다(지금까지 쓰던 방식):
   - 사회 관점: "L4 확정(D-0241, 우리 지문 청약 0.94 vs 기출 1.00, 단독 채점)"
   - 과학 실험: "L4 확정(D-0241, KX6 추가 뒤 우리 지문 1.00 vs 기출 1.34)"
   - 과학 그래프: "L3 거의, 세트에 씀(D-0241, 1.00 vs 1.58)"
   - 과학 표: "L3 거의, 세트에 씀(D-0241, 1.04 vs 1.69)"
   - 과학 사례: "L3 거의, 세트에 씀(D-0241, 1.00 vs 1.44)"
   표 제목 줄의 날짜를 2026-11-28 로 바꾸고, 기록 절 맨 끝에 한 줄: "- 2026-11-28 o5·o5c·o5d: 남은 칸 우리 지문 단독 채점. D-0241."

4. memory/CURRENT_STATE.md 에 지금 쓰는 꼴대로 한 줄: "2026-11-28 D-0241: 어려운 문제 10칸 모두 세트에 쓸 수 있음. 다음 = 세트 조립 설계(웹 스레드 '문제 세트 조립하고 시험하기')." 파일 크기 한도 경고가 있으면 줄이지 말고 보고만 한다.

5. 커밋·푸시(목록을 먼저 보여 준다): $V5/kind-experiment-v6.md, memory/decisions/D-0241-remaining-hard-cells.md, memory/DECISIONS.md, $SP/PROGRESS-hard.md, memory/CURRENT_STATE.md, $SP/CLI-o5d-close.md, docs/handoffs/ROADMAP-generation.md.
   메시지: "어려운 문제 남은 칸 정리(D-0241): 사회 관점·과학 실험 확정, 실험 규칙 KX7 뺌"
   push(force 금지). 거부되면 fetch 후 merge 하고 다시 push, 보고.

6. 보고: 1의 grep 결과, 바뀐 파일 목록, git log -1 --oneline, 푸시 결과.
```

## 쉬운 설명

- **무엇을:** 효과가 없던 "정답 두 단계" 줄을 실험 규칙에서 빼고, 이번 결과(사회 관점·과학 실험 확정, 과학 그래프·표·사례는 세트에 씀)를 결정 기록과 진척표에 적은 뒤 커밋합니다.
- **왜:** 다음 단계인 세트 조립이 어떤 칸을 어떤 설정으로 부를지 한곳에 정해 두려는 겁니다.
- **비용:** 없음.
