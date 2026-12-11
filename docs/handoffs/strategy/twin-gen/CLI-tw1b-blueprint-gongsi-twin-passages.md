# CLI 지시문: 최신 문항 생성기 + 공시 12번 설계도 → 2.00이 나온 공시 쌍둥이 지문 두 편에서 문항만 새로 만들기 (웹 2026-12-02 오후 3시대 KST)

> **보류(12-02 오후 4시).** Ghootae 방향: 고난도 〈보기〉는 지문과 함께 생성하는 쌍둥이 흐름을 먼저 더 본다. 이 지시문은 그 뒤 필요할 때 다시 본다.

결정: Ghootae 2026-12-02 14:28 카드 "2.0 나온 공시 쌍둥이 지문으로". (청약 지문은 손 문항 셋이 모두 1.25~1.5라 지문 천장이 낮아 보여서 뺐다. 이 지시문이 CLI-tw1을 대신한다. CLI-tw1은 돌리지 않는다.)
목적: 깊은 문항이 가능하다고 확인된 지문에서, 최신 생성기에 설계도만 넣어 만든 문항이 손으로 고친 판(2.00)에 얼마나 가까운지 본다. 지문은 손대지 않는다(지문 생성은 따로 검토).
**추정 비용: 약 $2.0 (상한 $3.5).** 지문 두 편 × 부정 발문 전체 실행 1회(V1·V2 두 문항, 수리 포함, 회당 약 $0.8~1.0). 지도(map.json) 만들기가 유료면 그 비용도 더한다. 블라인드는 codex라 0원.
이 지시문을 붙여 넣는 것이 아래 코드 수정·API 실행(상한 $3.5)과 커밋·푸시의 승인이다.

```
설계도 입력 시험 2(CLI-tw1b-blueprint-gongsi-twin-passages.md). V5=docs/experiments/deep-item-v5-2026-11-18, SP=docs/experiments/set-pattern-2026-11-18, TW=$SP/tw1b, BP=docs/handoffs/strategy/twin-gongsi12/BP-gen.md, L1D=$SP/loop1, F1D=$SP/fix1, S1D=$SP/short1.

0. 지킬 것: 오답 카드 파일 4개(content.ts, wrong-card.ts, wrong-card.test.ts, memory/OPEN_QUESTIONS.md), 그래프 파일, 규칙 파일(rules-*-v6.md, kind-*-v6.md, strategies-v6.md)은 건드리지 않는다. checkout·stash·restore·reset 금지, force push 금지. 남이 고친 미커밋 파일은 커밋하지 않는다. .env는 절대 커밋하지 않는다. 커밋 메시지에 모델 이름을 넣지 않는다. git log -1 --oneline을 적는다. $BP, $S1D/KEY.json, $L1D, $F1D가 있는지 확인한다(없으면 멈추고 보고).

1. 코드: TWIN_BP (API 비용 없음). RULES_V=6일 때만 켜진다. 주지 않으면 지금 동작이 한 글자도 바뀌지 않는다.
   a. run.mjs 머리 주석 한 줄: "v6.14 (2026-12-02) TWIN_BP=<설계도 경로>: 목표 기출 설계도를 3-assemble에 넣어 그 짜임의 쌍둥이 문항을 만든다(시험용). handoffs/strategy/twin-gen/CLI-tw1b-blueprint-gongsi-twin-passages.md"
   b. const TWIN_BP = V6 && process.env.TWIN_BP ? fs.readFileSync(path.resolve(process.cwd(), process.env.TWIN_BP), 'utf8') : ''; (RULES_V가 6이 아닌데 TWIN_BP를 주면 오류로 멈춘다.)
   c. TWIN_BP가 있으면 ONLY 실행의 '확정된 다른 버전' 글(keptText)을 넣지 않는다. 쌍둥이는 혼자 서는 문항이라 같은 지문 다른 버전과 겹침을 피하라는 지시가 설계도의 짝 선택을 막지 않게 하려는 것이다. 1-search·2-select 재사용은 그대로 한다.
   d. 3-assemble 지시문에서 출제 과정 블록(ASSEMBLE_A_V6 또는 ASSEMBLE_B_V6, 사례 블록이 붙으면 그 뒤) 바로 다음, "맨 끝에 아래 형식의 JSON" 앞에 아래 문단과 설계도 전문을 끼운다(문구 그대로):
      "[목표 기출 설계도 — 이번 문항은 아래 기출 문항의 짜임을 이 지문으로 옮긴 쌍둥이다. 설계도의 A(한 줄 설계), B(정답 선지 생성 원리), C(선지 다섯 개의 역할), E(〈보기〉가 줄 것 / 주지 말 것), F(쌍둥이로 옮길 때 지킬 것)를 따른다. D는 지문 조건인데 이번에는 지문이 이미 주어졌으므로, 이 지문에서 D와 F1~F3에 맞는 것(행동은 같고 한 가지 관계만 다른 짝 규정·개념, 경쟁 선지용 예외 문장, 1단 적용 선지용 다른 문단 규정)을 찾아 쓴다. 설계도에 나온 원래 주제·인물·직함·용어·사례는 쓰지 않는다. 설계도와 위 출제 과정이 부딪히면 설계도를 따른다. 단 공통 규칙의 금지(〈보기〉에 판정 낱말 쓰지 않기, 정답 하나, 지문 밖 지식 금지, 지문 예시 옮기기 금지)는 그대로 지킨다. 이 지문에 설계도의 짝이 없으면 억지로 만들지 말고 twinMap.fit을 'none'으로 적고 가장 가까운 짝으로 쓴다.]"
      그 뒤 줄에 설계도 파일 전문을 그대로 붙인다.
      JSON 안내에 문항마다 다음 필드를 더한다:
      "twinMap":{"fit":"good|partial|none","pair":"이 지문의 짝 두 쪽(지문 용어)과 두 쪽을 가르는 한 가지 관계","assignSteps":"정답 배정에 필요한 과정(〈보기〉에서 지문 개념으로 옮기는 단계들)","bait":"정답 착각이 자연스러운 〈보기〉 미끼 문장 원문","exception":"경쟁 선지에 쓴 예외 지문 문장 원문","roles":[{"n":1,"role":"정답|경쟁|1단 적용|짝 다른 쪽 받침"}]}
   e. 서버 확인(경고만, 재호출 없음): 3-assemble 직후와 최종본에서 아래를 확인해 $OUT/twin-check.json에 적는다.
      - T1 roles가 5개이고 n이 1~5를 하나씩 덮는다.
      - T2 role "정답"이 정확히 1개이고 그 n이 answer와 같다.
      - T3 role "경쟁"이 정확히 1개다.
      - T4 exception이 지문 문장에 들어 있다(공백 지우고 글자 일치, 아니면 지문 한 문장과 Dice ≥ 0.8).
      - T5 bait가 〈보기〉에 들어 있다(같은 방식, 최종본은 matchFactV6로 일치/유사/없음).
      - T6 fit 값.
   f. 시험: classify-v6 시험 전체 통과를 확인한다(코드가 classify를 안 건드려도 돌린다).

2. 지문 준비 (API 비용 없음, 지도는 아래 b 참고)
   a. 지문 두 편을 run.mjs 형식으로 만든다. 글자는 하나도 바꾸지 않는다.
      - twin-g12-construction: 건설 하도급 쌍둥이. 원문 = short1 블라인드에서 SHORT5에 쓴 지문($S1D/KEY.json으로 SHORT5 폴더를 찾아 그 BLIND.md의 지문 절). $L1D 의 FIX5 출력 지문과 글자 대조해 같은지 적는다.
      - twin-g12-mlm: 다단계·후원방문판매 쌍둥이. 원문 = short1 의 SHORT4 지문. $F1D 의 FIX4 출력 지문과 글자 대조.
      - $V5/passages/<id>/passage.txt(문단마다 "[N문단] " 머리, 기존 passages 형식과 같게), meta.json({"field":"social", "note":"공시12 쌍둥이 지문, 2026-12-01 short1에서 2.00"}).
   b. map.json: 기존 생성 지문(예: passages/gen32-T3-2/map.json)이 어떻게 만들어졌는지 git log·스크립트로 찾아 같은 방법으로 만든다. 유료면 비용을 적고 진행(상한 안). 만드는 도구를 못 찾으면 멈추고 보고한다(지도 없이 돌리지 않는다).
   c. 건조 실행 두 번(끝나면 건조 폴더 지움):
      - RULES_V=6 DRY_RUN=1 TWIN_BP=$BP PASSAGE=twin-g12-construction MODE=A KIND_V1=case KIND_V2=case OUT_NAME=out-tw1b-dry → 3-assemble 지시문에 설계도 문단·설계도 전문·twinMap 안내가 있고, 발문이 "적절하지 않은 것"이어야 한다.
      - 같은 줄에서 TWIN_BP를 빼면 → 설계도 문단·twinMap 안내가 하나도 없어야 한다(diff로 확인, 설계도 부분 말고 다른 차이가 있으면 멈추고 보고).
   d. 비용 추산을 적는다. 상한을 넘을 것 같으면 멈추고 보고한다.

3. 생성 (API) 지문마다 1회. CASE_FLOW는 주지 않는다(부정 발문 사례의 현재 기본 = 옛 순서). ANSWER는 주지 않는다.
   - RULES_V=6 TWIN_BP=$BP PASSAGE=twin-g12-construction MODE=A KIND_V1=case KIND_V2=case OUT_NAME=out-tw1b
   - RULES_V=6 TWIN_BP=$BP PASSAGE=twin-g12-mlm MODE=A KIND_V1=case KIND_V2=case OUT_NAME=out-tw1b
   각각 run.mjs → eval-repair.mjs(RULES_V=6 REPAIR=1) → 필요하면 leak-fix.mjs. 로그 $V5/out-tw1b-<id>-A.log. 각 1회뿐이고, 결함이 나와도 기록만 한다.
   기록 $TW/tw1b-record.md:
   - 문항 4개(지문 2 × V1·V2) 각각: twinMap 전문, twin-check(3-assemble 직후·최종), 수리 여부, 발문 되돌림, 결함 표시, 최종 〈보기〉·선지·정답, 선지별 해설 표(정오·근거 문장).
   - 수리가 정답 선지나 경쟁 선지를 바꿨으면 바뀌기 전·뒤를 나란히 적는다.
   - 참고로 나란히: 같은 지문의 SHORT5·SHORT4(손으로 고친 판, 2.00)의 〈보기〉·선지·정답.
   - 분류·평가는 하지 않는다.

4. 블라인드 $TW/blind/ (codex, 0원). $S1D/make_blind.py 를 $TW/make_blind.py 로 복사해 문항 목록만 바꾼다(풀이지 머리말·CODEX-PROMPT·run_eval.sh 문안 그대로, ** 와 발문 끝 "[3점]" 만 뺀다).
   - 문항 7개: 생성 C-V1, C-V2(건설), M-V1, M-V2(다단계), SHORT5, SHORT4(short1과 같은 문항), K-top-gongsi12(원본).
   - 폴더 V01~V07, random.seed(20261441), 8회씩. 키는 $TW/KEY.*. 출처 낱말 grep(short1 목록 + "tw1b", "twin", "TWIN"; 원본 지문 본문의 "공시"는 예외). 생성 문항 폴더 하나 먼저 8회 → 4개 이상 비면 멈추고 보고 → 나머지.
   - 결함 표시된 생성 문항도 블라인드에 넣되 보고서에 표시한다.

5. 집계 $TW/aggregate-out.md ($S1D/aggregate.py 복사). 문항별 평균·같음/중/아님·정답 일치·결함·평가 이유 전부, short1 점수와 나란히.
   미리 정한 판정 (결과를 보고 바꾸지 않는다):
   - 블라인드 유효: 공시 12번 ≥ 1.75. 아니면 "블라인드 무효".
   - 지문마다: 생성 두 문항 중 높은 쪽 − 같은 회차 SHORT ≥ −0.4 → "손 고친 판 수준" / 그 밖 "못 미침". 두 문항 평균도 같이 적는다.
   - 전체: 생성 4문항 중 1.75 이상이 하나라도 → "원본 수준 문항 나옴" / 1.5 이상만 → "기준 위" / 그 밖 → "기준 아래".
   - 함께 적기: 생성 문항별 twinMap.fit과 twin-check 통과 여부, 정답 번호, "한 문장·바로·쉽게·추론 부담이 낮" 계열 회차 수, 경쟁 선지를 짚은 평가 이유 수, ㉳ 이유 전부. SHORT·원본이 short1과 0.5 넘게 다르면 "채점기 흔들림".

6. 보고서 $SP/REPORT-tw1b.md(측정만, 실제 비용 포함) + REPORT-tw1b-human.md(5~8줄, 쉬운 말, 맨 위 판정 문구, 생성 문항 중 가장 높은 것의 〈보기〉·선지·정답 전문).

7. 커밋(목록 먼저 보여 주고): $V5/run.mjs, $V5/passages/twin-g12-*/, $V5/out-tw1b/, 새 로그, $TW/, $SP/REPORT-tw1b*.md, docs/handoffs/strategy/twin-gen/ 의 새·바뀐 md.
   메시지: "쌍둥이 설계도 입력(TWIN_BP): 공시 쌍둥이 지문 두 편에서 최신 생성기로 문항 생성 + 블라인드 (tw1b)". push(force 금지). 거부되면 fetch 후 merge 하고 다시 push, 보고.

8. 보고하고 멈춘다: 시험 결과, 지도 만든 방법과 비용, 건조 두 개(diff 결과), 실제 비용, 문항별 twinMap·twin-check 표, 수리가 정답·경쟁 선지를 바꿨는지, 문항별 점수표, 판정 세 줄, git log -1 --oneline, 푸시 결과, git status --short | wc -l.
```

## 설명 (쉬운 말)

- **무엇을:** 12-01 공시 쌍둥이에서 2.00이 나온 지문 두 편(건설 하도급, 다단계 판매)을 그대로 씁니다. 그 지문에 최신 문항 생성기 + 공시 12번 설계도를 넣어 문항만 새로 만듭니다(지문마다 두 문항, 모두 부정 발문).
  - 생성기에 "설계도 입력" 스위치를 더합니다. 주지 않으면 생성기는 지금과 똑같이 돕니다.
  - 생성기는 자기가 고른 짝, 미끼, 선지별 역할을 같이 적어 냅니다. 서버는 그게 실제 문항과 맞는지 기록만 합니다.
- **왜 이 지문인가:** 이 지문들은 깊은 문항(2.00)이 실제로 나온 지문입니다. 그래서 새 문항 점수가 낮으면 지문 탓이 아니라 생성기 탓이라고 읽을 수 있습니다.
- **비교 대상:** 같은 지문에서 손으로 고친 문항(2.00)과 공시 12번 원본을 같은 블라인드에 넣습니다.
- **판정은 미리 정해 둡니다:** 생성 문항이 손으로 고친 판과 0.4점 안이면 "손 고친 판 수준"입니다. 1.75 이상이 하나라도 나오면 "원본 수준 문항 나옴"입니다.
- **주의:** 이 지문들은 원래 공시 12번 설계도로 만든 지문이라, 설계도와 잘 맞는 게 당연합니다. 그래서 이번 시험은 "생성기가 설계도를 받아 문항 짜임을 따라가는가"만 봅니다. 아무 지문에나 통하는지는 다음 단계에서 봅니다.
