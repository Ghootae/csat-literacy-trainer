// jt14 (2026-12-06): jt12/call.mjs 를 바탕으로 기준 절차 v5 로 바꿈(CHANGES-from-jt12.md). 기출 GM7·AU17, 판 {기출}-v1|v2. LEVEL=L0~L3(단계적 풀기).
// 단계: bp1~bp3(설계도, 기출 폴더) / o(주제·개요) r(개요 검토) o2(개요 고치기) rr(다시 검토) w f g rw(8b 문체 다시 쓰기)
// 생성·고치기·다시 쓰기 gpt-6.2-sol, 설계도 검토·개요 검토 gpt-6.1-sol.
// 사용(저장소 루트): PAN=GM7|GM7-v1 STEP=… [LEVEL=L0|L1|L2|L3] [TR=-r2|-L1] [WR=-r2|-L1|-L1-r2] [CAND=문서] CAP=5 STOP_AT=5(1차) node docs/experiments/set-pattern-2026-11-18/jt24/call.mjs
// 종료: 2 API 실패, 3 장부 멈춤선, 4 형식 실패, 5 판당 상한 도달
import fs from 'node:fs'; import path from 'node:path'; import { fileURLToPath } from 'node:url'; import { createRequire } from 'node:module';
const DIR = path.dirname(fileURLToPath(import.meta.url)); const require = createRequire(path.join(process.cwd(), 'package.json'));
const PAN = process.env.PAN, STEP = process.env.STEP; const TR = process.env.TR || '', WR = process.env.WR || ''; const DRY = process.env.DRY === '1';
if (!/^(GM7|AU17|CS16|H16|L12|S12|S11)(-v[12]b?|-v1c)?$/.test(PAN || '')) throw new Error('판 이름 오류');
const G = PAN.split('-')[0];
const V1C = PAN.endsWith('-v1c');   // jt14c(CLI-jt14c-gm7-fact-rule.md): v1b 와 같되 V5 §14(주제는 실존, 세부는 논리만, 따로 기록). 바뀐 곳은 CHANGES-jt14c.md
const CS = ['CS16', 'H16', 'L12', 'S12', 'S11'].includes(PAN.split('-')[0]);   // jt21: 새 기출 셋 셋 다 jt15 와 같은 v5.3 흐름을 켠다(CS16 과 같음)
//   // jt15(CLI-jt15-consciousness16.md): 의식 16 (가)(나). v5.2 판단 모양·읽고 고치기·§14 사실 규칙을 켜되 주제는 고르고(고정 안 함), 장부 기준은 0(새 장부)
const V52 = (PAN.endsWith('-v1b') || V1C) || CS;   // 판단 모양(V5 §11)·읽고 고치기(rfx)·DEEPFIX 문장을 켬
const S14 = V1C || CS;   // V5 §14 문장 묶음을 켬
const V1B = PAN.endsWith('-v1b') || V1C;   // jt14b(CLI-jt14b-v1-retry.md): v1 두 판을 v5.2 로 같은 주제로 다시. 아래 V1B 표시가 jt14b 에서 바뀐 곳(CHANGES-jt14b.md)
let OpenAI; if (!DRY) { for (const p of ['openai', path.join(process.cwd(), 'packages/pipeline/node_modules/openai'), path.join(process.cwd(), 'packages/app/node_modules/openai')]) { try { OpenAI = require(p); OpenAI = OpenAI.default ?? OpenAI; break; } catch {} }
  if (!OpenAI) throw new Error('openai 패키지를 찾지 못했습니다'); }
if (!process.env.OPENAI_API_KEY && fs.existsSync('.env')) for (const line of fs.readFileSync('.env', 'utf8').split('\n')) { const m = line.match(/^\s*([A-Z0-9_]+)\s*=\s*"?([^"\n]*)"?\s*$/); if (m && !process.env[m[1]]) process.env[m[1]] = m[2]; }
const LEVEL = process.env.LEVEL || 'L0'; if (!/^L[0-3]$/.test(LEVEL)) throw new Error('단계 이름 오류'); const LV = +LEVEL[1];
const GEN_MODEL = 'gpt-6.2-sol', REVIEW_MODEL = 'gpt-6.1-sol', EFFORT = 'high';
const PRICE = { 'gpt-6.2-sol': [2, 10, 0.1], 'gpt-6.1-sol': [2, 10, 0.1] };
const MODEL = ['r', 'rr', 'bp2'].includes(STEP) ? REVIEW_MODEL : GEN_MODEL;
// 호출 종류별 예상 최대비($): jt9·jt10 장부 최댓값에 여유(jt11 값 그대로)
const EST = { bp1: 0.22, bp2: 0.10, bp3: 0.18, o: 0.27, r: 0.14, o2: 0.24, rr: 0.14, w: 0.18, f: 0.21, g: 0.21, rw: 0.16, rfx: 0.25 };
const CAP = +(process.env.CAP || 10), STOP_AT = +(process.env.STOP_AT || 9.6), PANCAP = +(process.env.PANCAP || 3.0); // 1차는 CAP=5 STOP_AT=5 로 실행. jt14b 는 CAP=5 STOP_AT=4.8 PANCAP=2.5, 이 지시분만 센다(cost-base-jt14b.txt = 시작 때 장부 합계를 뺌)
const cost = (m, u) => { const p = PRICE[m]; const c = u?.input_tokens_details?.cached_tokens || 0; return ((u.input_tokens - c) * p[0] + c * p[2] + u.output_tokens * p[1]) / 1e6; };
const LEDGER = path.join(DIR, 'cost-ledger.jsonl'), RES = path.join(DIR, 'cost-reserved.json'), LK = path.join(DIR, 'ledger.lockdir');
const ledger = () => fs.existsSync(LEDGER) ? fs.readFileSync(LEDGER, 'utf8').split('\n').filter(Boolean).map(l => JSON.parse(l)) : [];
const sum = a => a.reduce((x, r) => x + (r.costUSD || 0), 0);
const BASE = V1B ? +fs.readFileSync(path.join(DIR, V1C ? 'cost-base-jt14c.txt' : 'cost-base-jt14b.txt'), 'utf8').trim() : 0;
const sleep = ms => Atomics.wait(new Int32Array(new SharedArrayBuffer(4)), 0, 0, ms);
function locked(fn) { for (let i = 0; ; i++) { try { fs.mkdirSync(LK); break; } catch { if (i > 600) throw new Error('장부 잠금 대기 초과'); sleep(100); } } try { return fn(); } finally { fs.rmdirSync(LK); } }
const reserved = () => fs.existsSync(RES) ? JSON.parse(fs.readFileSync(RES, 'utf8')) : {};
const KEY = `${PAN}/${STEP}${TR}${WR}/${process.pid}`;

const R = n => fs.readFileSync(path.join(DIR, n), 'utf8').trim();
const D = path.join(DIR, PAN); fs.mkdirSync(D, { recursive: true }); const RD = f => fs.readFileSync(path.join(D, f), 'utf8').trim();
const GD = path.join(DIR, G); const GR = f => fs.readFileSync(path.join(GD, f), 'utf8').trim();
const RULES = R('RULES.txt'), E = R('E.txt'), ORIG = GR('ORIG.txt');
const BPSTEP = STEP.startsWith('bp'); const BP = BPSTEP || STEP === 'rw' ? '' : GR('BP.md');
const FIELD = { GM7: '사회(법)', AU17: '과학', CS16: '인문', H16: '인문', L12: '사회', S12: '과학', S11: '과학' }[G]; const POS = G === 'AU17' || G === 'S12' || G === 'S11';   // GM7 부정 발문, AU17 긍정 발문
const SL = { GM7: 'L', AU17: 'S', CS16: 'H', H16: 'H', L12: 'L', S12: 'S', S11: 'S' }[G];
const CHAINON = fs.existsSync(path.join(GD, 'chain.flag')) && GR('chain.flag') === '사슬';   // 설계도 H절 방식(bp.py 가 chain.flag 에 적음)
const CHAIN = CHAINON ? R('CHAIN.txt') : '';
const T1 = R('V4-T1.txt'), PRIORITY = R('V4-PRIORITY.txt'), TABLE = R('V4-TABLE.txt'), SCOPE = R('V4-SCOPE.txt'), LAW = G === 'GM7' ? (V1C ? R('V4-LAW.txt').replace('조문·요건은 확실히 아는 것만 쓴다', '조문·요건 세부가 확실하지 않으면 지문이 요건으로 명시하고 §14 기록에 남긴다') : R('V4-LAW.txt')) : '', TITLES = R(`TITLES-${SL}.txt`);
// V5 §14 '바뀌는 곳'(jt14c): Q5 질문 끝 / 우선순위 판정 1번 설명 / 결론표 1번 불통과 줄
const S14Q5 = S14 ? " 확실히 알지 못하는 세부는 '확인 못 함'으로 적되, 그것만으로 고칠 것·불통과로 판정하지 않는다. 대신 그 세부를 지문이 규칙으로 명시했는가, 지문 안에서 논리적 문제(모순·적용 범위 빈틈으로 정오가 갈림)가 있는가를 적는다." : '';
const S14P1 = S14 ? " 1번은 주제(분야·제도·원리)의 실존과 중심 관계를 본다. 세부 조문·적용 범위·해석의 '확인 못 함'은 1번 불통과 사유가 아니다(§14)." : '';
const CURRIC = R('CURRIC.md'), MAP = R(`MAP-${SL}.txt`), OSTEP = { GM7: 2, AU17: 3, CS16: 3, H16: 3, L12: 3, S12: 1, S11: 3 }[G];   // CURRIC.md·V5 1절 단계 정의로 센 원본 주제의 교과 거리(근거는 CHANGES-from-jt13.md)
const STEPDEF = "교과 거리(단계): 0 = 지문의 중심 개념이 [교과 개념표]의 개념 자체 / 1 = 교과 개념을 바로 적용한 대표 사례·제도 / 2 = 교과 밖 중간 개념 하나를 거침 / 3+ = 둘 이상 거치거나 닿지 않음.";
// v5.1(V5 9·10절): 쓰기 지시 둘 [v5.1 쓰기 지시], 표 〈보기〉 지시, 개요 (14) 표 설계, 개요 검토 Q10
const TABLEON = ORIG.split('\n').filter(l => /^>\s*\|/.test(l)).length >= 2;   // 원본 〈보기〉에 표(인용 안 '|' 줄 둘 이상)
const V51 = ` [v5.1 쓰기 지시] ${R('V51-WRITE.txt')}` + (TABLEON ? ` [표 〈보기〉 지시] ${R('V51-TABLE.txt')}` : '');
const O14 = TABLEON ? "\n(14) 표 설계: 행·열 이름, 선지마다 쓰는 칸과 정오를 가르는 계산·비교 한 줄. 행·열 수는 원본 ±1, 선지 판정에 쓰지 않는 칸은 넣지 않는다." : '';
const Q10 = TABLEON ? "\nQ10 표 설계: (14)대로면 선지마다 정오가 표 값과 지문 규칙으로 하나로 정해지는가, 쓰지 않는 칸이 있는가? (이 질문은 통과·불통과 판정에 넣지 않는다. '## 결론' 첫 줄은 기존 형식 그대로 쓰고, 그 바로 다음 줄에 `Q10 표 설계: 통과` 또는 `Q10 표 설계: 고칠 것 — 이유 한 줄` 로 적는다.)" : '';
const li = t => t.split('\n').filter(l => l.startsWith('- ')).map(l => l.slice(2).trim());
const banned = () => li(R('banned-topics.md')).concat(li(GR('banned-own.md')), fs.existsSync(path.join(GD, 'topics.md')) ? li(GR('topics.md')) : []).join('; ');
const NEWTOPIC = '주제는 그 분야의 교과서·백과사전·전문 자료에 실제로 설명되는 대상·원리이고, 평가원이 독서 지문으로 낼 만한 것(교과와 이어지고 배울 가치가 있는 원리)이어야 한다. 이름을 붙일 수 있다는 것만으로는 안 된다. 지문의 중심 개념과 그 관계는 그 분야의 실제 내용이어야 하고, 지문이 \'~라고 하자\'로 새로 세운 관계로만 잇지 않는다.';
const FIXED = V1B ? fs.readFileSync(path.join(DIR, `${G}-v1`, 'topic-r2.txt'), 'utf8').trim() : '';   // jt14b 주제 고정: 같은 기출 v1 의 주제(topic-r2.txt)
const TOPIC = () => V1B ? `분야는 ${FIELD}. 이 판은 주제를 고르지 않는다. 주제는 "${FIXED}"로 고정한다(같은 주제를 일부러 쓴다. 주제 금지 목록 검사는 하지 않는다). 고등학생이 처음 읽어도 낯설지 않게 쓴다(규칙 E-12).` + (G === 'GM7' ? ' 실제로 있는 법·제도만 쓴다(가상 조례 금지).' : '') + (LAW ? '\n' + LAW + '\n' : '') : `분야는 ${FIELD}. 원본과 이 목록의 주제는 피한다: ${banned()}. 고등학생이 처음 읽어도 낯설지 않은 소재를 고른다(규칙 E-12).` + (G === 'GM7' ? ' 실제로 있는 법·제도만 쓴다(가상 조례 금지).' : '') + ' ' + NEWTOPIC + (LAW ? '\n' + LAW + '\n' : '');
const FACT = SL === 'S'
  ? "실제 과학 가운데 네가 정의·관계를 확실히 아는 개념만 쓴다. 정의식은 학계 정의와 같게 쓰고, 단순화가 필요하면 〈보기〉 머리 문장에 '다른 조건은 고려하지 않는다'로 처리한다. 확실하지 않은 수치·관계는 쓰지 않는다. '보류', '확인 필요' 표시나 거절은 하지 않는다."
  : "네가 확실히 아는 개념·제도·학설만 쓴다. 실제 내용과 다르게 단정하지 않고, 확실하지 않은 내용은 쓰지 않는다. '보류', '확인 필요' 표시나 거절은 하지 않는다.";
const LOCK = "정답과 경쟁 선지의 역할 문장과 거짓 자리(개요 (9))는 설계도 H절과 같아야 한다. 검토 지적이나 검사 결과를 반영할 때 역할 문장, 거짓 자리, 거짓을 지우는 데 필요한 것(지문만 / 〈보기〉만 / 둘 다), 실제 판단 종류, 미끼, 정답·경쟁 선지 번호, 〈보기〉의 값은 바꾸지 않는다. 너무 쉽다는 지적은 설계도 D절이 막으라고 한 길(결론을 미리 묶은 문장 등)을 막는 방식으로 고친다. 설계도 H절의 '비교 축'도 바꾸지 않는다.";
const FSPLIT = "설계도 F절은 '옮길 판단 구조'와 '원본의 구현 사례'(옮길 때 고정하지 않음)로 나뉜다.";
const OUTLINE_E = "(11) 표현 계획: [표현 규칙]의 용어표를 미리 낸다. 사슬·판정에 쓰지 않는 전문 디테일은 개요에 넣지 않는다(E-3).";
const WRITE_E = "지문은 [표현 규칙]을 지킨다. 출력 끝에 '## 용어표'와 '## 문장표'를 더한다.";
const EVENTS = "〈보기〉의 사건 수와 선지 배분은 설계도 I절(원본)을 따른다. 사건이 둘 이상이면 사건마다 여러 선지가 그 사건을 다르게 판단한다. 〈보기〉의 단서·유보 문장은 정답·경쟁 선지 판정에만 걸리게 쓴다.";
const CHAINW = "다섯 선지는 앞부분 사슬을 함께 써도 된다. 마지막 고리(어느 성질·결과로 잇는가)는 선지마다 다르게 한다.";
const AXIS = "H절 끝에 '비교 축'을 적는다. 정답이 닮은 짝 가르기면 학생이 대조해야 하는 둘, 둘이 겉으로 같은 점(미끼가 되는 공통점), 실제로 다른 점(정오가 갈리는 점)을 한 줄씩. 정답이 사슬이면 건너뛰면 틀리는 중간 고리와, 그 고리를 건너뛰는 지름길이 왜 그럴듯한지 한 줄씩. 방식(닮은 짝 / 사슬)을 먼저 적는다.";
const POSNOTE = POS ? "\n원본 발문은 긍정 발문(가장 적절한 것)이다. B절에 '발문: 가장 적절한 것'을 적는다." : '';
const EXPNOTE = G === 'S11' ? "\n[실험 〈보기〉 — 원본 특징] 원본 〈보기〉는 측정·관찰 서술이다: 연구자의 목적·개입 순서 문장이 없고, 수치가 없고, 맨 끝에 '(단, …)' 변인 고정 괄호가 있다. 이것을 원본의 특징으로 설계도 E절(〈보기〉 조건)·H절과 개요 (3)절에 적는다(원본이 그러할 뿐, 새 규칙이 아니다)." : '';   // jt24 (CLI-jt24 1단계)
const REDO = "지난 판은 위 점검에서 걸렸다. 같은 자리가 걸리지 않게 쓴다. 설계도 H절과 LOCK 은 그대로 지킨다.";
const RULESREF = CHAINON ? '[규칙]과 [사슬 규칙]' : '[규칙]'; const CH_MAT = CHAINON ? ` [사슬 규칙] ${CHAIN}` : '';
// v5 4절 단계적 풀기. L2 부터 경쟁 선지 기준을 느슨하게, L3 은 설계도 H절 대신 문항 유형·발문 방향.
// jt14b(V5 §11 판단 모양): 설계도 H절 뒤에 [H절 판단 모양](정답·경쟁 선지의 근거의 꼴·학생 걸음). L2 는 경쟁 선지 몫을, L3 은 전체를 뺀다.
const SHLOCK = V52 && !BPSTEP ? GR('H-SHAPE-lock.txt') : '';
const SHAPEBLK = V52 && !BPSTEP && LV < 3 ? `[H절 판단 모양] 정답·경쟁 선지는 소재·수치를 바꾸되 이 근거의 꼴과 학생 걸음을 지킨다.\n${LV === 2 ? SHLOCK.split('\n[경쟁 선지')[0] : SHLOCK}\n` : '';
const SHAPE3 = SHAPEBLK ? " 점검 실패(특히 7-4·7-8)를 고칠 때 근거의 꼴이나 걸음을 바꿔 메우지 않는다. 원본에 없는 판별 절차·시험을 새로 들이거나 기준값을 계산하게 바꾸지 않는다. 대조가 약하다는 지적이면 원본과 같은 꼴(예: 구체 예시)로 대조를 또렷하게 한다." : '';   // V5 §11 심는 자리 3번 문장
const L2COMP = "경쟁 선지는 정답과 같은 자료를 다른 판단으로 쓰는 그럴듯한 오답인가(H절의 판단 종류와 같을 필요 없음)";
const L3S = "원본과 같은 문항 유형(〈보기〉 적용)과 발문 방향, 같은 분야, 비슷한 난도. 정답은 지문의 핵심 관계를 〈보기〉에 적용해야 풀린다.";
const LOCKL = LV >= 3 ? L3S + " 검토 지적이나 검사 결과를 반영할 때 문항 유형과 발문 방향, 정답·경쟁 선지 번호, 〈보기〉의 값은 바꾸지 않는다. 너무 쉽다는 지적은 설계도 D절이 막으라고 한 길(결론을 미리 묶은 문장 등)을 막는 방식으로 고친다."
  : LV === 2 ? LOCK + " 단, '실제 판단 종류'는 정답에만 적용하고 경쟁 선지에는 적용하지 않는다." : LOCK;
const SCOPEL = LV >= 3 ? "**2번(문항 짜임)이 보는 범위 [L3]:** 원본과 같은 문항 유형(〈보기〉 적용)과 발문 방향, 같은 분야, 비슷한 난도인가, 정답이 지문의 핵심 관계를 〈보기〉에 적용해야 풀리는가, " + L2COMP + "? " + SCOPE.slice(SCOPE.indexOf('**나머지 세 선지는'))
  : LV === 2 ? SCOPE + ' ' + L2COMP + '?' : SCOPE;
if (LV >= 3 && !SCOPE.includes('**나머지 세 선지는')) throw new Error('V4-SCOPE 의 나머지 세 선지 문장 없음');
// jt15(CLI-jt15 2-b·2-c): 원본이 (가)(나) 두 글이면 R8 문장, 짜임 칸 두 줄(두 글의 관계 / 선지마다 쓰는 글), (가)(나) 따로 센 문단 수.
const PARTS = ORIG.includes('### (가)');
const R8P = "원문이 (가)(나)이면 쌍둥이도 (가)(나), 문단 역할표를 따른다.";
const FRAME2 = PARTS ? "설계도 G절(원문 짜임)의 짜임 칸 두 줄: ① '두 글의 관계: ' 한 줄(같은 대상 다른 해석 / 같은 상위 주제를 이어 받음 / 대립 / 기타 중 하나와 한 줄 이유), ② '선지마다 쓰는 글: ' 한 줄(선지 번호마다 (가)·(나) 중 어느 글을 쓰는지)." : '';
const PARTRULE = PARTS ? ` [(가)(나) 두 글] ${R8P} 지문은 '### (가)'와 '### (나)' 머리로 두 글을 나누어 쓰고(머리는 한 줄에 그것만, 문단은 각 글 안에서 [1문단]부터 센다), 두 글은 필자가 다른 글처럼 쓰되 개요·설계도 G절의 '두 글의 관계'와 '선지마다 쓰는 글'을 그대로 지킨다. (가)·(나) 문단 수와 길이(원본 해당 글의 0.9~1.1배)는 따로 지킨다.` : '';
const SCOPEL2 = SCOPEL + (SHAPEBLK ? ' ([H절 판단 모양]의 근거의 꼴·학생 걸음도 같은가)' : '') + (PARTS ? ' (또한 두 글의 관계와 선지마다 쓰는 글이 설계도 G절 짜임 칸 두 줄과 같은가)' : '');
const REDOL = LV >= 3 ? REDO.replace('설계도 H절과 LOCK 은', 'LOCK 은') : REDO;
const O0 = V1B ? `(0) 주제: 이 판의 주제는 "${FIXED}"로 정해져 있다(주제를 고르지 않는다). 후보 셋 대신 이 주제 한 줄만 같은 표 형식으로 개요 (1) 앞에 적는다. | 지도 번호(없으면 없음) | 주제 | 중심 원리(그 분야 자료에 실제로 설명되는 것) | 가장 가까운 교과 개념(과목·번호) | 중간 개념 | 단계 | 설계도 F절 '옮길 판단 구조'를 이 원리로 옮길 수 있는가 |. ${STEPDEF} 원본 주제의 교과 거리는 ${OSTEP}단계다. 단계는 신호로만 적는다. 주제는 바꾸지 않고, F절을 어떻게 옮기는지를 (1)에 적는다.` : ((LV >= 1 ? `(0) 주제 후보: 주제는 이 분야의 실제 원리·제도면 지도 밖이어도 된다. [교과 개념표]로 단계를 적는다(신호). ${STEPDEF} 원본 주제의 교과 거리는 ${OSTEP}단계다. 개요 (1) 앞에 후보 셋을 표로 낸다. | 주제 |`
  : `(0) 주제 후보: [주제 지도]에서 고른다. 지도 안의 개념을 그대로 골라도 되고, 지도 속 두 개념 사이의 개념(두 항목 번호를 적음)을 골라도 된다. ${STEPDEF} 원본 주제의 교과 거리는 ${OSTEP}단계다. 개요 (1) 앞에 후보 셋을 표로 낸다. | 지도 번호 | 주제 |`)
  + " 중심 원리(그 분야 자료에 실제로 설명되는 것) | 가장 가까운 교과 개념(과목·번호) | 중간 개념 | 단계 | 설계도 F절 '옮길 판단 구조'를 이 원리로 옮길 수 있는가 |. 먼저 설계도 F절 '옮길 판단 구조'를 옮길 수 있는 후보만 남기고, 그 안에서 단계가 낮은 후보를 먼저 고른다. 단계 한도는 없다. 원본보다 단계가 많은 후보를 고르면 이유를 한 줄 적는다. 셋 중 하나를 고르고 이유를 적는다.");
const O5 = LV >= 3 ? `(5) 정답 설계: ${L3S} 이 주제에서 정답을 어떻게 만드는지, 정답 시비 위험과 막는 문장.`
  : "(5) 정답 설계: 설계도 H절의 역할 문장·거짓 자리·미끼를 이 주제에서 무엇으로 옮기는지, 정답 시비 위험과 막는 문장.";
const O6 = LV >= 2 ? `(6) 경쟁 선지 설계: ${L2COMP}. 이 주제에서 무엇으로 만드는지, 경쟁 선지 판정이 정답 판정을 대신하지 않는 이유.`
  : "(6) 경쟁 선지 설계: 설계도 H절의 경쟁 선지 역할과 실제 판단 종류를 이 주제에서 무엇으로 옮기는지, 경쟁 선지 판정이 정답 판정을 대신하지 않는 이유.";
const O7 = LV >= 3 ? `(7) 정답 선지 초안 한 문장. ${L3S}` : "(7) 정답 선지 초안 한 문장(설계도 H절의 문법 꼴).";
const O9END = LV >= 3 ? "설계도 H절과 나란히 적고 같은지 한 줄로 밝힌다(적기만 하고 판정하지 않는다)." : "설계도 H절과 나란히 적고 같은지 한 줄로 밝힌다.";
const O13 = "(13) 새 주제의 말로 옮긴 비교 축: 표로 | 원본의 일반 역할 | 새 주제의 대응 | 바꾼 곳 표시 |. " + (LV >= 3 ? `${L3S} 설계도 H절의 비교 축과 같은지 한 줄로 적는다(적기만 하고 판정하지 않는다).` : "설계도 H절의 비교 축을 이 주제에 맞게 한 줄씩 옮기되 판단 종류 자체는 바꾸지 않는다.");
// 해석(메인 세션): V5 4절 표가 V4 우선순위 목록의 2번 줄보다 앞선다(V5 머리말). L2 는 덧붙이고 L3 은 그 줄을 바꾼다.
const P2 = (PRIORITY.match(/^2\. 문항 짜임:.*$/m) || [])[0]; if (!P2) throw new Error('V4-PRIORITY 의 2번 줄 없음');
const PRIORITYL = LV >= 3 ? PRIORITY.replace(P2, () => `2. 문항 짜임 [L3]: ${L3S} 경쟁 선지는 L2 기준(${L2COMP})`)
  : LV === 2 ? PRIORITY.replace(P2, () => `${P2} [L2] ${L2COMP}`) : PRIORITY;
const byL3 = (title, base) => LV >= 3 ? `${title}: 개요가 다음에 맞는가? '${L3S}'` : `${title}: ${base}`;
const Q1 = byL3('Q1 뼈대', "개요가 설계도 F절 '옮길 판단 구조' 가운데 정답과 경쟁 선지를 가르는 판단 구조를 이 주제에서 옮겼는가? 지문이 학생이 이어야 할 고리를 한 문장으로 이미 이어 주지 않는가?");
const Q2 = byL3('Q2 정답 거짓 자리', "정답의 거짓(긍정 발문이면 참 근거)이 설계도 H절과 같고, 지우는 데 필요한 것이 H절과 같은가? 그보다 쉬운 길(〈보기〉 겉모양만, 지문 한 문장만)로 지워지지 않는가?");
const Q3 = byL3('Q3 미끼', "설계도 H절의 미끼가 이 개요에서 실제로 작동하는가?");
const Q4 = "Q4 경쟁 선지: " + (LV >= 2 ? L2COMP + '?' : "설계도 H절의 실제 판단 종류와 같은 판단을 요구하는가?") + " 경쟁 선지 판정만으로 정답 정오가 드러나지 않는가?";
const Q8 = LV >= 3 ? byL3('Q8 분해표', '') + " 개요 (9)·(13)의 'H절과 같은지'는 적혀 있어도 판정하지 않는다."
  : LV === 2 ? `Q8 분해표: 개요 (9)의 역할 문장·거짓 자리와 정답의 실제 판단 종류, (13)의 비교 축이 설계도 H절과 같은가? 정답의 판단 종류 자체가 바뀌었으면 표시했어도 불통과다. ${L2COMP}?`
  : "Q8 분해표: 개요 (9)의 역할 문장·거짓 자리·실제 판단 종류와 (13)의 비교 축이 설계도 H절과 같은가? 판단 종류 자체가 바뀌었으면 표시했어도 불통과다.";
const DEEPFIX = V52 && LV < 3 ? "정답이 얕아졌다는 표시가 있으면 [H절 판단 모양]의 근거의 꼴대로 비교 축이 드러나게 표현을 고친다. 새 판별 절차·시험·계산 걸음을 들이지 않는다. 표현으로 안 되면 고치지 않는다(7-8 은 신호)." : LV >= 3 ? `정답이 얕아졌다는 표시가 있으면 다음에 맞도록 정답 선지와 관련 문장을 고친다: '${L3S}'` : "정답이 얕아졌다는 표시가 있으면 H절 '비교 축'이 정답 판정에 필요하도록 정답 선지와 관련 문장을 고친다.";
const needAI = t => ['A. 한 줄 설계', 'B.', 'C.', 'D.', 'E.', 'F.', 'G.', 'H.', 'I. 〈보기〉 크기'].filter(h => !new RegExp('^## ' + h.replace(/[.〈〉]/g, m => '\\' + m), 'm').test(t));
const sect = (t, h) => { const i = t.lastIndexOf(h); if (i < 0) throw new Error(h + ' 없음'); return t.slice(i).trim(); };
const bpSecs = letters => { const t = BP.split('\n'); const idx = t.map((l, i) => [l, i]).filter(([l]) => /^## [A-I]\./.test(l)); const out = []; idx.forEach(([l, i], k) => { if (letters.includes(l[3])) out.push(t.slice(i, k + 1 < idx.length ? idx[k + 1][1] : t.length).join('\n').trim()); }); return out.join('\n\n'); };
const part = (doc, h) => { const m = [...doc.matchAll(new RegExp('(?<=^|\\n)[ \\t]*' + h + '[ \\t]*\\n([\\s\\S]*?)(?=\\n## |$)', 'g'))]; if (!m.length) throw new Error(h + ' 없음'); return m[m.length - 1][1].trim(); };
const bpIn = [`../${G}/ORIG.txt`, `../${G}/BP.md 전문`, '../RULES.txt (jt5 RULES: 2절+7절 표+8절)'].concat(CHAINON ? ['../CHAIN.txt'] : []);
let prompt, out, need, inputs;
if (STEP === 'rfx') { out = `rf-fix${WR}.md`; need = '## 지문'; const src = process.env.CAND; if (!src) throw new Error('CAND 없음');   // jt14b(V5 §12 단계 2): 읽고 고치기(유료 한 번)
  const MR = path.join(DIR, '..', '..', '..', 'handoffs', 'strategy', 'twin-gen', 'jt14', 'mock-readfix'); const QF = fs.readFileSync(path.join(MR, 'QF.md'), 'utf8').trim();
  inputs = ['docs/handoffs/strategy/twin-gen/jt14/mock-readfix/QF.md (그대로)', `${PAN}/rf-read${WR}.md (걸리는 곳)`, `../${G}/H-SHAPE-lock.txt (원본 판단 모양, 정답·경쟁 선지 몫)`, `${PAN}/${src}.md (판 전체)`, '../E.txt (표현 규칙)', '../V51-WRITE.txt'].concat(TABLEON ? ['../V51-TABLE.txt'] : []);
  const mile = R('V4-8B.txt').split('\n').filter(l => l.startsWith("출력에 '## 이정표 대조'"))[0]; if (!mile) throw new Error('V4-8B 이정표 대조 줄 없음');
  const shp = LV >= 3 ? '(없음: L3 은 설계도 H절에 묶이지 않는다)' : (LV === 2 ? SHLOCK.split('\n[경쟁 선지')[0] : SHLOCK);
  prompt = `${QF}\n[걸리는 곳] ${RD(`rf-read${WR}.md`)}\n[원본 판단 모양] ${shp}\n[판] ${RD(src + '.md')}\n[표현 규칙] ${E}${V51}${PARTRULE ? '\n' + PARTRULE.trim() + ' 지문의 \'### (가)\'·\'### (나)\' 머리와 각 글의 문단 수를 그대로 둔다.' : ''}\n${mile.replace('다시 쓰기 전 판([지문])', '고치기 전 판([판])').replaceAll('다시 쓴 판', '고친 판')}`;
} else if (STEP === 'rw') { out = `rw${WR}.md`; need = '## 바꾼 곳'; const src = process.env.CAND; if (!src) throw new Error('CAND 없음');
  inputs = [`${PAN}/${src}.md ## 지문·## 문항`, `../${G}/ORIG.txt 의 지문`, `../style-${SL}.md`, '../V4-8B.txt (V4 부록 A + V5 8절 8b 지시 + 이정표 대조)', '../E.txt (표현 규칙)', '../V51-WRITE.txt'].concat(TABLEON ? ['../V51-TABLE.txt'] : []);
  const dr = RD(src + '.md'); const op = ORIG.slice(ORIG.indexOf('## 지문') + 5, ORIG.indexOf('## 문항')).trim();
  prompt = `${R('V4-8B.txt')}\n[지문] ${part(dr, '## 지문')}\n[문항] ${part(dr, '## 문항')}\n[원본] ${op}\n${SHAPEBLK}[표현 규칙] ${E}${V51}\n[문체 견본] ${R(`style-${SL}.md`)}${SHAPE3 ? '\n' + SHAPE3.trim() : ''}${PARTRULE ? '\n' + PARTRULE.trim() + ' 지문의 \'### (가)\'·\'### (나)\' 머리와 각 글의 문단 수를 그대로 둔다.' : ''}`;
  if (process.env.RWFIX === '1') prompt += '\n지문은 문단으로 된 글로만 쓴다. 바꾼 내역·목록·표를 쓰지 않는다.';
} else if (BPSTEP) {
  if (PAN !== G) throw new Error('설계도는 기출 폴더');
  const R8 = R('RULES8.txt'), EX1 = R('EX1.txt'), EX2 = R('EX2.txt'), EX3 = R('EX3.txt'); const B = f => RD('bp-api/' + f);
  fs.mkdirSync(path.join(D, 'bp-api'), { recursive: true });
  if (STEP === 'bp1') { out = 'bp-api/c1.md'; need = 'AI'; inputs = [`${G}/ORIG.txt`, '../RULES8.txt (규칙 8절)', '../EX1.txt (공시 12 설계도, jt 출력 언급 뺌)', '../EX2.txt (노자 16 설계도)', '../EX3.txt (jt5/bp-api/BP-gen.md 약물 19 설계도)', '../V4-F.txt (V4 5절 F절 쓰는 법)'].concat(TABLEON ? ['../V51-TABLE.txt'] : []);
    prompt = `너는 수능 국어 독서 영역 출제 연구자다. [원본 문항]은 수능 기출이다. 이 문항의 쌍둥이(주제가 다른 같은 짜임의 문항)를 만들 수 있게 생성용 설계도를 쓴다. [형식 예시]는 다른 세 기출(법, 인문, 과학)의 설계도다. 같은 절(A~I)과 같은 깊이로 쓰되, 내용은 이 원본에서만 끌어낸다. 정답은 원본 문항을 직접 풀어 확인한다.
H절은 [규칙] 8절의 선지 분해 절차를 따른다: 정답·경쟁 선지를 조각 명제로 쪼개고 → 조각마다 출처(지문 몇째 문단 / 〈보기〉)·참거짓 → 거짓 자리 → 추상 구조 → 역할 문장 → 거짓을 지우는 데 필요한 것(지문만 / 〈보기〉만 / 둘 다) → 실제 판단 종류(겉모양이 아니라 학생이 내리는 판단) → 미끼(정답 착각이 자연스러운 이유, 규칙 8-13대로 겹마다 따로). 경쟁 선지는 '맞는데 틀려 보이는 선지' 하나를 골라 같은 방식으로 쪼갠다. 계산이 있으면 대상마다 계산을 적는다. ${AXIS}
I절은 〈보기〉 크기(표면 행·칸 수, 머리 문장 수; 이야기면 인물·사건·문장·글자 수)와 칸·사건 → 선지 대응을 적는다.${POSNOTE}${EXPNOTE}${PARTS ? '\n[(가)(나) 두 글] 원본은 (가)(나) 두 글이다. ' + R8P + ' G절은 문단 역할표를 (가)·(나) 따로 쓰고 ' + FRAME2 + ' 이 두 줄에 쌍둥이가 지킬 값을 적는다.' : ''}${TABLEON ? '\n[표 〈보기〉 지시] ' + R('V51-TABLE.txt') + '\n원본 〈보기〉 표의 행·열 구조와 선지마다 쓰는 칸을 B절에 적는다.' : ''}
${R('V4-F.txt')}
출력 형식: '## A. 한 줄 설계' ~ '## I. 〈보기〉 크기'.
[원본 문항] ${ORIG} [규칙] ${R8} [형식 예시 1: 공시 12 설계도] ${EX1} [형식 예시 2: 노자 16 설계도] ${EX2} [형식 예시 3: 약물 19 설계도] ${EX3}`;
  } else if (STEP === 'bp2') { out = 'bp-api/c2.md'; need = '## 결론'; inputs = [`${G}/bp-api/c1.md`, 'ORIG.txt'];
    prompt = `너는 수능 국어 독서 영역 출제 연구자다. [설계도]는 다른 연구자가 [원본 문항]을 보고 쓴 생성용 설계도다. 원본을 직접 풀어 보고, 고치지 말고 판정과 제안만 적는다. 질문마다 '통과 / 고칠 것' + 이유 두세 줄 + 고칠 것이면 제안 하나.
P1 정답·계산: 설계도가 적은 정답 번호·계산이 원본과 맞는가?
P2 거짓 자리: 정답의 거짓 자리와 '지우는 데 필요한 것'이 원본에서 실제로 그러한가? 더 정확한 자리가 있는가?
P3 미끼: 정답 착각이 자연스러운 이유가 원본 〈보기〉에서 실제로 작동하는 것인가? 빠진 미끼가 있는가?
P4 경쟁 선지: 고른 선지가 원본에서 가장 '맞는데 틀려 보이는' 선지인가? 실제 판단 종류가 겉모양이 아니라 학생이 내리는 판단으로 적혔는가?
P5 옮길 뼈대(F절): 주제를 바꿔도 남아야 할 것과 원본 고유의 것을 섞지 않았는가? 쌍둥이가 이 절만 보고 같은 짜임을 만들 수 있는가?
P6 지문 금지(D절): 쌍둥이가 쉬워지는 길(결론을 묶은 문장, 사슬 전체 예시 등)을 막았는가?
P7 비교 축: 원본 정답 판정에 실제로 그 대조(또는 그 중간 고리)가 필요한가? 더 정확한 축이 있는가?${POSNOTE}
출력: '## 결론'(그대로 써도 됨 / 고친 뒤 써야 함), '## P1'~'## P6', '## P7'.
[설계도] ${B('c1.md')} [원본 문항] ${ORIG}`;
  } else if (STEP === 'bp3') { out = 'bp-api/c3.md'; need = 'AI'; inputs = [`${G}/bp-api/c1.md`, `${G}/bp-api/c2.md`, 'ORIG.txt', '../RULES8.txt', '../V4-F.txt (2차: 고치기에도 F절 단락)'];
    prompt = `[설계도]는 네가 쓴 것, [검토]는 다른 연구자의 판정이다. '고칠 것'마다 고치고, 고치지 않는 것은 이유를 한 줄 적는다. 원본을 다시 풀어 확인한다. 출력: '## 검토 대응'(P1~P7 한 줄씩), 이어서 A~I 절 전체.
${R('V4-F.txt')}
검토 제안이 이 F절 규칙(나머지 세 선지는 고정하지 않음)과 어긋나면 따르지 않고, 따르지 않은 제안과 이유를 맨 끝에 적는다.
${PARTS ? '[(가)(나) 두 글] ' + R8P + ' G절에 ' + FRAME2 + ' 이 있어야 하며 없으면 더한다.\n' : ''}${process.env.FMTFIX ? `[형식 실패] 지난번 설계도는 형식 확인에서 걸렸다: ${process.env.FMTFIX}. 같은 A~I 절 형식으로 다시 내되 이 점을 고친다. ${AXIS}\n` : ''}[설계도] ${B('c1.md')} [검토] ${B('c2.md')} [원본 문항] ${ORIG} [규칙] ${R8}`;
  } else throw new Error('STEP 오류');
} else if (STEP === 'o') { out = `outline${TR}.md`; need = '## 개요'; inputs = bpIn.concat(['../E.txt', '../V4-T1.txt', '../V4-PRIORITY.txt'].concat(LAW ? ['../V4-LAW.txt'] : [], [ `../banned-topics.md, ../${G}/banned-own.md, ../${G}/topics.md (주제 이름만)`], ['../CURRIC.md'], LV >= 1 ? [] : [`../MAP-${SL}.txt`]));
  prompt = `너는 수능 국어 독서 영역(${FIELD}) 출제자다. [원본 문항]은 수능 기출이고, [설계도]는 이 문항의 생성용 설계도다(정답 생성 원리 B절, 선지 역할 C절, 지문 조건 D절, 〈보기〉 조건 E절, 옮길 뼈대 F절, 원문 짜임 G절, 정답·경쟁 선지 분해 H절, 〈보기〉 크기 I절). ${FSPLIT} ${RULESREF}을 지킨다. 주제는 다음과 같다: ${TOPIC()}
[주제 규칙]
${T1}
지금은 지문과 문항을 쓰지 않는다. 쓰기 전에 개요만 짠다. 개요에는 다음을 모두 넣는다.
${O0}
(1) 주제와 개념: 첫 줄은 '주제 이름: …' 한 줄(고른 주제의 이름). 이어서 설계도 F절 '옮길 판단 구조'의 역할마다 이 주제에서 무엇으로 옮기는지(한 줄씩), 왜 이 주제가 F절을 만족하는지. 중심 개념이 실제로 설명되는 자료·분야를 적고, 개념 관계마다 "실제 원리 / 지문 가정" 표시를 단다.${PARTS ? ' 절 끝에 ' + FRAME2 + ' 이 두 줄을 이 주제에서 어떻게 그대로 지키는지 같은 두 줄 꼴로 적는다(선지마다 쓰는 글은 원본과 같게).' : ''}${S14 ? " 표시의 값은 세 가지다: '실제 원리' / '지문 가정' / '실제 분야, 세부 미확인'(분야·제도는 실제로 있으나 그 세부 조문·수치·적용 범위가 실제와 맞는지 확실하지 않아 지문이 규칙으로 명시하는 것)." : ''}
(2) 기능 구성표: 쌍둥이 문단마다 | 역할 | 이 문단이 다음 문단에 넘겨주는 것 | 새 정보 수 | 선지가 쓰는 정보 | 개념 뒤 구체 사례 |. 원본 G절과 같은 표를 원본에 대해서도 한 번 적어 나란히 둔다. 설계도 D절의 '갖출 것'을 어디에 두고 '말하면 안 될 것'을 어떻게 피하는지도 적는다. ${PARTS ? "표는 (가) 표와 (나) 표를 따로 둔다(원본 표도 따로). " + R8P + " 절 끝에 '쌍둥이 문단 수 (가): a', '쌍둥이 문단 수 (나): b', '쌍둥이 문단 수: N' 세 줄(a·b·N은 숫자, N = a + b). " : "절 끝에 '쌍둥이 문단 수: N' 한 줄(N은 숫자)."}
(3) 〈보기〉 계획: 설계도 E·I절대로(줄 것 / 주지 말 것, 크기).${EXPNOTE}
${O5}
${O6}
${O7}
(8) 확인할 사실 목록: 정의·관계마다 근거와 확실도(확실 / 대체로 / 불확실).
(9) 정답·경쟁 선지 분해표: 두 선지마다 조각 명제 · 출처(지문 몇째 문단 / 〈보기〉) · 참/거짓 · 역할 문장 · 거짓 자리 · 그 거짓을 지우는 데 필요한 것(지문만 / 〈보기〉만 / 둘 다) · 실제 판단 종류. ${O9END}
(10) 나머지 세 선지: 각각 쓰는 〈보기〉 정보와 지문 문장 한 줄, 〈보기〉 없이 지문만으로 풀리지 않는 이유 한 줄, 묻는 판단 한 줄. 다섯 선지가 묻는 판단이 서로 겹치지 않음을 표로 보인다${CHAINON ? '(앞부분 사슬은 함께 써도 되고 마지막 고리가 선지마다 달라야 한다)' : ''}.
${OUTLINE_E}
(12) 내려놓은 조건: [조건 우선순위]에서 5번(원본 문단과의 대응)만 내려놓을 수 있다. 무엇을 왜 내려놓았는지 적는다.
${O13}${O14}
출력 형식: '## 개요' 아래 (0)~(${TABLEON ? 14 : 13}) 절. 절 머리는 '### (0) …' ~ '### (${TABLEON ? 14 : 13}) …' 꼴로 쓴다.
${FACT}
[조건 우선순위] ${PRIORITYL}
[원본 문항] ${ORIG} [설계도] ${BP} ${SHAPEBLK}[규칙] ${RULES}${CH_MAT} [표현 규칙] ${E}${V51}
[교과 개념표] ${CURRIC}${LV >= 1 ? '' : `\n[주제 지도] ${MAP}`}`;
} else if (STEP === 'r' || STEP === 'rr') { const src = STEP === 'r' ? `outline${TR}` : `outline2${TR}`; out = STEP === 'r' ? `outline-review${TR}.md` : `outline-rereview${TR}.md`; need = '## 결론';
  inputs = [`${PAN}/${src}.md ## 개요`, `../${G}/BP.md B·C·D·F·G·H·I절`, `../${G}/ORIG.txt`, '../V4-T1.txt', '../V4-PRIORITY.txt', '../V4-TABLE.txt', '../V4-SCOPE.txt', `../TITLES-${SL}.txt`, '../CURRIC.md', '금지 주제 이름 목록'].concat(LAW ? ['../V4-LAW.txt'] : []);
  const OL = sect(RD(src + '.md'), '## 개요');
  const own = fs.existsSync(path.join(D, `topic${TR}.txt`)) ? RD(`topic${TR}.txt`) : '';
  const tp = fs.existsSync(path.join(GD, 'topics.md')) ? li(GR('topics.md')) : []; const oi = tp.indexOf(`${own}(${PAN})`);
  const ban = V1B ? '(없음: 이 판은 주제를 고정했다. 주제 금지 목록 검사는 하지 않는다. 우선순위 판정 줄의 금지목록은 통과로 적는다.)' : li(R('banned-topics.md')).concat(li(GR('banned-own.md')), oi < 0 ? tp : tp.slice(0, oi)).join('; ');
  prompt = `너는 수능 국어 독서 영역(${FIELD}) 문항 검토자다. 아래 [개요]는 다른 출제자가 지문을 쓰기 전에 짠 개요다. 개요를 고치지 말고 판정과 제안만 적는다. 질문마다 '통과 / 고칠 것 / 판단 못 함'과 이유 두세 줄, 고칠 것이면 제안 하나. ${FSPLIT}
[2번(문항 짜임)의 범위] ${SCOPEL2}
${Q1}
${Q2}
${Q3}
${Q4}
Q5 사실: 정의·관계가 실제 내용과 맞는가? 맞음 / 과장·단순화 / 틀림 / 확인 못 함. 네가 확실히 아는 것만 '맞음/틀림'.${S14Q5}
Q6 짜임: 원본 G절의 문단 역할과 견주어 나열로 읽힐 문단이 있는가? 기능 구성표대로라면 정보가 한 문단에 몰리지 않는가? 앞 문단이 뒤 문단의 핵심 개념을 이해하는 데 실제로 쓰이는가?
Q7 나머지 셋: 각 선지가 〈보기〉 정보와 지문 문장을 실제로 써야 판정되는가? 〈보기〉 없이 지문만으로 풀리는 선지가 둘 이상인가? 다섯 선지가 서로 다른 판단을 묻는가? (나머지 세 선지가 원본 선지와 같은 판단을 물을 필요는 없다.)
${Q8}
Q9 소재: (가) 중심 개념과 관계가 실제 분야에서 설명되는 것인가? 지문 가정으로만 세운 관계가 있는가? (나) 평가원이 이 주제로 독서 지문을 낼 만한가(교과와 이어지는 원리인가, 배울 가치가 있는가)? [기출 지문 제목]과 견주어 본다. 또 이 주제의 교과 거리(단계)를 [교과 개념표]로 세어 원본(${OSTEP}단계)과 견주어 적어라: '원본보다 가벼움(단계가 많음) / 같음 / 무거움'. ${STEPDEF} 이 비교는 신호로만 적고 통과·불통과에 넣지 않는다. (다) 내려놓은 조건이 5번뿐인가([조건 우선순위])? (라) 법 주제는 한국의 실제 법·제도만 쓴다. 외국 법이면 우선순위 1번 불통과.${LAW ? '\n' + LAW : ''}${Q10}
[주제 규칙]
${T1}
[우선순위 판정] 조건 우선순위 1번(실제로 있고 수능 지문감인 주제), 2번(문항 짜임), 3번(지문의 기능 구성과 구체성)을 각각 통과/불통과로 적고, 주제 금지 목록 위반 여부도 적는다. 어느 우선순위가 왜 안 맞는지 적는다.${S14P1}
결론은 아래 [결론 표]로 낸다.
${S14 ? TABLE.replace(' 또는 금지 목록 위반 |', ' 또는 금지 목록 위반.' + S14P1 + ' |') : TABLE}
출력 형식: 맨 위 '## 결론'(그대로 써도 됨 / 고친 뒤 써야 함 / 주제를 바꿔야 함), 이어서 '## Q1'~'## Q${TABLEON ? 10 : 9}', '## 우선순위 판정'. 맨 마지막 줄은 아래 형식 그대로 적어라(코드가 읽는다): \`우선순위판정: 1=통과 ; 2=통과 ; 3=통과 ; 금지목록=통과\` 꼴(각 값은 통과 또는 불통과, 금지목록은 통과 또는 위반).
[기출 지문 제목] ${TITLES}
[주제 금지 목록] ${ban}
[조건 우선순위] ${PRIORITYL}
[개요] ${OL} [설계도] ${bpSecs('BCDFGHI')} ${SHAPEBLK}[원본 문항] ${ORIG}
[교과 개념표] ${CURRIC}`;
} else if (STEP === 'o2') { out = `outline2${TR}.md`; need = '## 개요'; inputs = bpIn.concat(['../E.txt', `${PAN}/outline${TR}.md ## 개요`, `${PAN}/outline-review${TR}.md`, '../V4-PRIORITY.txt']);
  const OL = sect(RD(`outline${TR}.md`), '## 개요'), RV = RD(`outline-review${TR}.md`); const redo = process.env.NEEDRR === '1';
  prompt = `너는 수능 국어 독서 영역(${FIELD}) 출제자다. [개요]는 네가 짠 개요이고, [검토]는 다른 검토자의 판정이다. 검토의 '고칠 것'마다 고치고, 고치지 않는 것은 이유를 적는다. 주제는 바꾸지 않는다. ${FSPLIT} ${redo ? '검토가 안 맞는다고 한 우선순위(2번 문항 짜임, 3번 지문 기능 구성)의 결정을 그 자리에서 다시 정한다. 낱말만 바꾸지 않는다. 고친 개요는 같은 검토 전체를 다시 받는다.' : '고치기는 F절 필수 판단, 정보 출처, 선지 정오의 짝, 기능 구성을 바꾸지 않는다.'} 개요만 낸다.${PARTRULE}
${LOCKL} ${FACT}
출력 형식: '## 검토 대응'(Q1~Q9 한 줄씩), '## 개요'((0)~(${TABLEON ? 14 : 13}), 절 머리는 '### (0) …' ~ '### (${TABLEON ? 14 : 13}) …' 꼴). (1) 첫 줄 '주제 이름: …', (2) 기능 구성표(쌍둥이·원본 나란히)와 ${PARTS ? "'쌍둥이 문단 수 (가): a'·'쌍둥이 문단 수 (나): b'·'쌍둥이 문단 수: N'(N = a + b), (1) 끝의 짜임 칸 두 줄('두 글의 관계: …', '선지마다 쓰는 글: …')" : "'쌍둥이 문단 수: N'"}, (11) 용어표, (12) 내려놓은 조건, (13) 새 주제의 말로 옮긴 비교 축(| 원본의 일반 역할 | 새 주제의 대응 | 바꾼 곳 표시 |)${TABLEON ? '과 (14) 표 설계(행·열 이름, 선지마다 쓰는 칸과 정오를 가르는 계산·비교 한 줄)' : ''}을 빠뜨리지 않는다.
[조건 우선순위] ${PRIORITYL}
[원본 문항] ${ORIG} [설계도] ${BP} ${SHAPEBLK}[규칙] ${RULES}${CH_MAT} [개요] ${OL} [검토] ${RV} [표현 규칙] ${E}${V51}`;
} else if (STEP === 'w') { out = `draft${WR}.md`; need = '## 지문'; const redoW = WR.endsWith('-r2'), RWIN = `rewrite-input${WR.replace(/-r2$/, '')}.txt`; inputs = bpIn.concat(['../E.txt', `${PAN}/approved.md`], redoW ? [`${PAN}/${RWIN} (지난 판 점검의 실패 항목)`] : []);
  prompt = `너는 수능 국어 독서 영역(${FIELD}) 출제자다. [개요]대로 지문 한 편과 〈보기〉 문항 하나를 쓴다. 개요에 없는 개념·사실은 더하지 않는다. 지문 길이는 원본의 0.9~1.1배(공백 뺀 글자 수), 문단 수와 문단마다의 역할은 개요 (2) 기능 구성표대로. ${FSPLIT} 설계도 D절의 '갖출 것'을 갖추고 '말하면 안 될 것'을 쓰지 않는다. 〈보기〉는 설계도 E·I절대로 쓰고, 표가 있으면 마크다운 표로. 발문은 원본 문항과 같은 꼴. 정답 선지는 개요 (7)의 문법 꼴과 (9)의 조각을 지킨다. 나머지 네 선지는 판단 하나씩, 단순하게, ${CHAINON ? '' : '서로 다른 판단. '}${WRITE_E} ${EVENTS}${CHAINON ? ' ' + CHAINW : ''}${redoW ? ' ' + REDOL : ''}${PARTRULE}
${LOCKL} ${FACT}
출력 형식: '## 지문'(문단 사이 빈 줄 하나), '## 문항'(발문, 〈보기〉, ①~⑤), '## 정답'(번호 하나), '## 경쟁 선지'(번호와 두 줄), '## 분해표'
[원본 문항] ${ORIG} [설계도] ${BP} ${SHAPEBLK}[규칙] ${RULES}${CH_MAT} [개요] ${RD('approved.md')} [표현 규칙] ${E}${V51}${redoW ? ' [지난 판 점검 결과] ' + RD(RWIN) : ''}`;
} else if (STEP === 'f' || STEP === 'g') {
  const src = STEP === 'f' ? `draft${WR}` : process.env.CAND; if (!src) throw new Error('CAND 없음');
  const suf = src.startsWith('draft') ? WR : '-final' + WR;
  out = STEP === 'f' ? `final${WR}.md` : `ground${WR}.md`; need = '## 지문';
  const marks = RD(`marks${suf}.txt`);
  inputs = ['../RULES.txt', '../E.txt', `${PAN}/${src}.md ## 지문·## 문항·## 분해표`, `${PAN}/check${suf}.md`, `${PAN}/struct-check${suf}.md`, `${PAN}/marks${suf}.txt (코드 점검 표시·정답 깊이 신호)`, `../${G}/BP.md G·H절`, `${PAN}/approved.md`, `../${G}/ORIG.txt`].concat(STEP === 'g' ? [`${PAN}/answer-ground${WR}.md`, `${PAN}/solve-${src}.md`].filter(f => fs.existsSync(path.join(DIR, f))) : []);
  const dr = RD(src + '.md'); const opt = f => fs.existsSync(path.join(D, f)) ? RD(f) : '(없음)';
  prompt = `너는 수능 국어 독서 영역 출제자다. [지문]과 [문항]은 네가 쓴 것이고, [검사]와 [구조 점검]은 다른 검사자의 결과다. 문장 표현만 고친다. 제도·사실·칸 구성·정답 번호·선지 역할은 바꾸지 않는다. 검사가 정답 시비나 다른 풀이 길을 지적했으면 그것을 막는 표현을 고르고, 근거를 한 문장에 몰아 쓰지 않는다. 사실이 '틀림'·'과장'이면 범위를 좁히거나 뺀다. 구조 점검에서 실패한 항목은 역할 문장·거짓 자리를 바꾸지 않는 범위에서 근거 배치·표현으로 고친다. 고칠 것이 없으면 그대로 낸다.${STEP === 'g' ? " [정답 근거 재확인]은 다른 검사자가 정답의 근거를 인용해 보인 것이고, [마지막 풀이]에서는 정답이 서지 않은 풀이가 있었다. 정답·근거 문장을 분명히 한다." : ''} ${WRITE_E}${PARTRULE}
${LOCKL}
출력 형식: '## 바꾼 곳'(바꾼 문장 전후, 이유 한 줄), '## 지문', '## 문항', '## 정답', '## 경쟁 선지', '## 분해표', '## 용어표', '## 문장표'
[규칙] ${RULES} [지문] ${part(dr, '## 지문')} [문항] ${part(dr, '## 문항')} [분해표] ${part(dr, '## 분해표')} [검사] ${RD(`check${suf}.md`)} [구조 점검] ${RD(`struct-check${suf}.md`)}${STEP === 'g' ? ' [정답 근거 재확인] ' + RD(`answer-ground${WR}.md`) + ' [마지막 풀이] ' + opt(`solve-${src}.md`) : ''} [표현 규칙] ${E}${V51}
[초고 점검 표시] ${marks}. 길이·문단은 개요 (2) 기능 구성표에 맞춰 고친다. ${DEEPFIX} 정답·경쟁 선지 번호와 정오는 바꾸지 않는다. [설계도 G절·H절] ${bpSecs('GH')} ${SHAPEBLK}[개요] ${RD('approved.md')} [원본] ${ORIG}${SHAPE3 ? '\n' + SHAPE3.trim() : ''}`;
} else throw new Error('STEP 오류');
const TAG = BPSTEP ? '' : ['o', 'r', 'o2', 'rr'].includes(STEP) ? TR : WR; const NAME = STEP + TAG;
fs.writeFileSync(path.join(D, NAME + '-prompt.md'), prompt);
if (DRY) { console.log(NAME, 'DRY', prompt.length); process.exit(0); }
// 장부 예약
const refuse = locked(() => { const L = ledger(), res = reserved(); const tot = sum(L) - BASE, pend = Object.values(res).reduce((a, r) => a + r.est, 0);
  const pan = sum(L.filter(r => r.pan === PAN)); const est = EST[STEP];
  if (tot >= STOP_AT || tot + pend + est > CAP) return [3, `장부 멈춤: 누적 $${tot.toFixed(3)} + 진행 $${pend.toFixed(2)} + 예상 $${est}`];
  if (!BPSTEP && pan + est > PANCAP) return [5, `상한 도달: 판 누적 $${pan.toFixed(3)} + 예상 $${est} > $${PANCAP}`];
  res[KEY] = { pan: PAN, est }; fs.writeFileSync(RES, JSON.stringify(res)); return null; });
if (refuse) { console.log(refuse[1]); process.exit(refuse[0]); }
const release = () => locked(() => { const res = reserved(); delete res[KEY]; fs.writeFileSync(RES, JSON.stringify(res)); });
fs.appendFileSync(path.join(D, 'inputs.md'), `## ${NAME} (${MODEL})\n` + inputs.map(x => '- ' + x).join('\n') + '\n\n');
const t0 = Date.now(); console.log(`[${PAN}/${NAME}] 호출 중 (${MODEL}, ${EFFORT})`);
let dropped = null, res;
const client = new OpenAI({ maxRetries: 0, timeout: 60 * 60 * 1000 });
const call = opts => client.responses.stream({ model: MODEL, ...opts, input: [{ role: 'user', content: prompt }] }).finalResponse();
const fail = e => { release(); fs.writeFileSync(path.join(D, NAME + '-error.txt'), String(e.stack || e)); console.log('실패:', String(e.message).slice(0, 300)); process.exit(2); };
try { res = await call({ reasoning: { effort: EFFORT } }); }
catch (e) { if (e.status === 400 && /reasoning|effort|unsupported/i.test(String(e.message))) { dropped = `reasoning.effort (${String(e.message).slice(0, 160)})`; try { res = await call({}); } catch (e2) { fail(e2); } } else fail(e); }
fs.writeFileSync(path.join(D, out), res.output_text);
const c = cost(MODEL, res.usage);
const up = path.join(D, 'usage.json'); const log = fs.existsSync(up) ? JSON.parse(fs.readFileSync(up, 'utf8')) : [];
log.push({ step: NAME, model: res.model, seconds: Math.round((Date.now() - t0) / 1000), optionDropped: dropped, costUSD: c, usage: res.usage }); fs.writeFileSync(up, JSON.stringify(log, null, 2));
locked(() => { fs.appendFileSync(LEDGER, JSON.stringify({ time: new Date().toISOString(), pan: PAN, step: NAME, model: res.model, input_tokens: res.usage.input_tokens, cached_tokens: res.usage.input_tokens_details?.cached_tokens || 0, output_tokens: res.usage.output_tokens, costUSD: c }) + '\n'); const r = reserved(); delete r[KEY]; fs.writeFileSync(RES, JSON.stringify(r)); });
console.log(`[${PAN}/${NAME}] 완료 ${Math.round((Date.now() - t0) / 1000)}초 $${c.toFixed(3)} (누적 $${(sum(ledger()) - BASE).toFixed(2)})`);
const bad = m => { fs.writeFileSync(path.join(D, NAME + '-FORMAT-FAIL.txt'), m); console.log('형식 실패: ' + m); process.exit(4); };
if (need === 'AI') { const miss = needAI(res.output_text); if (miss.length) bad('A~I 절 머리 없음: ' + miss.join(', '));
  if (STEP === 'bp3') { const t = res.output_text; fs.writeFileSync(path.join(D, 'BP.md'), t.slice(t.search(/^## A\./m)).trim() + '\n'); } }
else if (STEP === 'o2') { const t = res.output_text.slice(res.output_text.lastIndexOf('## 개요')); if (!res.output_text.includes('## 개요') || !['2', '12', '13'].concat(TABLEON ? ['14'] : []).every(n => new RegExp('^#{2,5}.*\\(' + n + '\\)', 'm').test(t))) bad('개요 (2)·(12)·(13)' + (TABLEON ? '·(14)' : '') + ' 절 머리 없음'); }
else if (!res.output_text.includes(need)) bad(`${need} 없음`);
