// jt3 (2026-12-03): jt2/call.mjs 복사 후 프롬프트(개요 (9)(10), Q8, LOCK·FACT, 분해표)와 상한만 바꿈. 생성 gpt-6.2-sol, 개요 검토 gpt-6.1-sol.
// 옵션은 noja1/gen.mjs 와 같음(responses.stream, reasoning effort high, maxRetries 0, 타임아웃 60분, 재시도 없음).
// 모델이 받지 않는 옵션이 있으면 그 옵션만 빼고 한 번 다시 부르며(거부된 호출은 과금 없음) usage.json 의 optionDropped 에 적는다.
// 사용(저장소 루트): PAN=A-SOL3 STEP=o|r|o2|w|f node docs/experiments/set-pattern-2026-11-18/jt2/call.mjs   (w 단계는 S_NAME=루터 처럼 〈보기〉 인물 이름 필요)
import fs from 'node:fs'; import path from 'node:path'; import { fileURLToPath } from 'node:url'; import { createRequire } from 'node:module';
const DIR = path.dirname(fileURLToPath(import.meta.url)); const require = createRequire(path.join(process.cwd(), 'package.json'));
let OpenAI; for (const p of ['openai', path.join(process.cwd(), 'packages/pipeline/node_modules/openai'), path.join(process.cwd(), 'packages/app/node_modules/openai')]) { try { OpenAI = require(p); OpenAI = OpenAI.default ?? OpenAI; break; } catch {} }
if (!OpenAI) throw new Error('openai 패키지를 찾지 못했습니다');
if (!process.env.OPENAI_API_KEY && fs.existsSync('.env')) for (const line of fs.readFileSync('.env', 'utf8').split('\n')) { const m = line.match(/^\s*([A-Z0-9_]+)\s*=\s*"?([^"\n]*)"?\s*$/); if (m && !process.env[m[1]]) process.env[m[1]] = m[2]; }
const PAN = process.env.PAN, STEP = process.env.STEP; const [AB, GEN0] = PAN.split('-'); const GEN = GEN0.replace(/\d+$/, '');
const MODELS = { SOL: 'gpt-6.2-sol', ASTRA: 'gpt-6.2-astra' }, REVIEW_MODEL = 'gpt-6.1-sol', EFFORT = 'high';
const PRICE = { 'gpt-6.2-sol': [2, 10, 0.1], 'gpt-6.1-sol': [2, 10, 0.1], 'gpt-6.2-astra': [8, 40, 0.4] }; // $/1M: 입력, 출력, 캐시 입력 (공식 표준 요금표)
const MODEL = STEP === 'r' ? REVIEW_MODEL : MODELS[GEN]; if (!MODEL) throw new Error('판 이름 오류');
const CAP = 2, STOP_AT = Number(process.env.STOP_AT || 1.9);
const cost = (m, u) => { const p = PRICE[m] || [0, 0, 0]; const c = u?.input_tokens_details?.cached_tokens || 0; return ((u.input_tokens - c) * p[0] + c * p[2] + u.output_tokens * p[1]) / 1e6; };
let cum = 0; for (const d of fs.readdirSync(DIR)) { const f = path.join(DIR, d, 'usage.json'); if (fs.existsSync(f)) for (const e of JSON.parse(fs.readFileSync(f, 'utf8'))) cum += e.costUSD || 0; }
if (cum >= STOP_AT) { console.log(`누적 $${cum.toFixed(2)} >= $${STOP_AT}: 멈춤(상한 $${CAP})`); process.exit(3); }
const R = n => fs.readFileSync(path.join(DIR, n), 'utf8').trim(); const RULES = R('RULES.txt'), BP = R('BP.txt'), BPC = R('BP-CDFG.txt'), BPH = R('BPH.txt'), ORIG = R('ORIG.txt');
const D = path.join(DIR, PAN); fs.mkdirSync(D, { recursive: true }); const RD = f => fs.readFileSync(path.join(D, f), 'utf8').trim();
const sect = (t, h) => { const i = t.indexOf(h); if (i < 0) throw new Error(h + ' 없음'); return t.slice(i).trim(); };
const TOPIC = AB === 'A' ? '아리스토텔레스 해석사. (가)는 이슬람 철학 쪽 해석자 한 사람, (나)는 기독교 학자 세 사람을 시대순으로, 〈보기〉 인물 S는 기독교 신학 쪽 사람. 인물은 네가 고른다.' : '아리스토텔레스 해석사. (가) 이븐 루시드, (나) 아퀴나스 → 오컴 → 르페브르 데타플(시대순), 〈보기〉 S = 루터. 인물과 다루는 원전 범위는 바꾸지 않는다.';
const RECAST = AB === 'A' ? '인물을 바꿔도 되지만 정답·경쟁 선지 역할은 바꾸지 않는다.' : '인물·원전 범위는 바꾸지 않고 칸·근거 배치·선지 표현만 바꾼다.';
const FACT = "확인 못 한 사실은 쓰지 않는다. 그 사실이 필요한 칸은 네가 확실히 아는 다른 사실로 바꾸거나 그 문장을 뺀다. '보류', '확인 필요' 같은 표시를 남기거나 쓰기를 거절하지 않는다.";
const LOCK = "정답과 경쟁 선지의 역할 문장(개요 (9))은 설계도 H절의 원본 역할과 같아야 한다. 검토 지적이나 검사 결과를 반영할 때 역할 문장과 정답·경쟁 선지 번호는 바꾸지 않는다. 너무 쉽다는 지적은 근거를 여러 문장·칸으로 흩거나 판정 기준을 미리 말하는 문장을 빼서 고친다. 거짓의 종류(어느 조각이 거짓인지, 조각 사이 평가가 거짓인지)를 바꿔서 고치지 않는다.";
let prompt, out, need;
if (STEP === 'o') { out = 'outline.md'; need = '## 개요';
  prompt = `너는 수능 국어 독서 영역 출제자다. [원본 문항]은 수능 기출이고, [설계도]는 이 문항의 정답이 어떻게 만들어졌는지와 원문 짜임(G절)이다. [규칙]을 지킨다. 주제는 다음과 같다: ${TOPIC}
지금은 지문과 문항을 쓰지 않는다. 쓰기 전에 개요만 짠다. 개요에는 다음을 모두 넣는다.
(1) 인물: (가)·(나) 인물과 〈보기〉 S, 각자의 시대와 진영. 정답 짝 P(설계도의 설혜 자리)와 S가 같은 진영인 이유.
(2) 원문 칸 대응표: 원문 문단 역할(G절)마다 쌍둥이 문단이 무엇을 쓰는지. (나) 사상가 문단마다 같은 칸(시대 배경 → 저술 → 원전을 무엇으로 보았나 → 무엇을 받아들이고 비판했나 → 자기 진영·신앙과의 관계)에 들어갈 내용을 한 줄씩. (나)의 시대순 태도 변화를 한 줄로.
(3) 〈보기〉 계획: S의 목적, 기존 해석 비판, 원전의 구체 주장 하나 비판과 대안. 원본 〈보기〉 크기 안(공백 포함 약 300자, 3~4문장).
(4) 사실-선지 표: 선지 ①~⑤ 마다 대상 인물·칸, 쓰는 〈보기〉 사실, 판정(적절/부적절), 깊이. 정답과 경쟁 선지 표시.
(5) 정답 설계: P와 S의 같은 행동, 반대 목적, 틀린 라벨(P 문단에 반쯤 걸리는 말인 이유), 학생이 어느 칸 몇 문장을 모아야 틀린 이유가 드러나는지(한 문장으로 풀리면 안 된다), 정답 시비 위험(우기는 학생이 낼 반론과 그것을 막는 지문 문장).
(6) 경쟁 선지 설계: 왜 반대로 보이는지, 학생이 무엇을 옮겨야 맞게 판정하는지. 지문이 〈보기〉의 판정 기준을 미리 말하지 않게 할 방법.
(7) 정답 선지 초안 한 문장. 원본 정답과 같은 문법 꼴: '{S}는 X라고 보았으므로, (나)의 P가 ~하며 드러낸 ~이 A한다고 보겠군'. X와 A는 〈보기〉에서, P가 드러낸 입장은 지문 P 문단에서 온다.
(8) 확인할 사실 목록: 실제 인물의 견해·저작 단정마다 출처와 확실도(확실 / 대체로 / 불확실). 불확실한 것은 쓰지 않을 계획이면 그렇게 적는다.
(9) 정답·경쟁 선지 분해표: 두 선지마다 조각 명제 · 출처(지문 몇째 문단 / 〈보기〉) · 참/거짓 · 역할 문장('누구의 어떤 입장을, 누구의 어떤 목적이나 기준으로 평가했고, 거짓이 어디서 생기는가'). 설계도 H절의 원본 역할과 나란히 적고 같은지 한 줄로 밝힌다.
(10) 나머지 세 선지: 각각 실제로 써야 하는 지문·〈보기〉 정보 한 줄, 선지에 적힌 S의 판단만으로 답이 나오지 않는 이유 한 줄.
${FACT}
출력 형식: '## 개요' 아래 (1)~(10) 절.
[원본 문항] ${ORIG} [설계도] ${BP} [규칙] ${RULES}`;
} else if (STEP === 'r') { out = 'outline-review.md'; need = '## 결론'; const OL = sect(RD('outline.md'), '## 개요');
  prompt = `너는 수능 국어 독서 영역 문항 검토자다. 아래 [개요]는 다른 출제자가 지문을 쓰기 전에 짠 개요다. 개요를 고치지 말고 판정과 제안만 적는다.
고정 질문 여덟 개. 질문마다 '통과 / 고칠 것 / 판단 못 함' + 이유 두세 줄 + (고칠 것이면) 구체적 제안 하나.
Q1 같은 진영: 정답 짝 P와 〈보기〉 S가 같은 진영·학파인가? 같은 행동(기존 해석 비판 등 개요가 정한 행동)을 하는가?
Q2 반쯤 걸리는 라벨: ⑤ 초안의 틀린 라벨이 개요대로 쓴 P 문단에 반쯤 맞게 들리는가? 그리고 관련 칸을 모으면 분명히 틀린가(정답 시비 위험은 없는가)?
Q3 옮기기 한 단계: 정답과 경쟁 선지에서, 〈보기〉나 지문 계획이 판정 기준을 그대로 말해 학생이 옮길 일이 없어지는 곳이 있는가?
Q4 지름길: 개요 단계에서 보이는 지름길이 있는가? (상식만으로 판정, 한 사실이 정답을 너무 쉽게 정함, 한 선지 판정이 다른 선지 정오를 정함)
Q5 사실: 개요 (8)의 사실, 특히 P·S 및 정답 설계·경쟁 선지에 쓰는 사실이 맞는가? 과장·단순화·틀림·확인 못 함으로 나누어 적는다.
Q6 짜임: 원본 G절(두 진영, (나) 시대순 태도 변화, 사상가 문단 같은 칸)과 맞는가? 사상가 문단마다 같은 칸이 채워져 있는가?
Q7 선지 문장: 정답 선지 초안이 불필요하게 복잡하거나 가리키는 대상이 둘로 읽히는가?
Q8. 개요 (9)의 정답·경쟁 선지 역할 문장이 설계도 H절 원본 역할과 같은가? 정답은 각 조각이 참이고 '평가가 성립하는가'에서만 거짓인가(원본이 그렇다면)? 경쟁 선지는 겉보기 공통점이 아니라 S의 기준을 적용해야 판정되고, 그 판정만으로 정답의 정오가 드러나지 않는가? (통과 / 고칠 것 / 판단 못 함, 고칠 것이면 제안 하나)
맨 위에 결론 한 줄: "그대로 써도 됨 / 고친 뒤 써야 함 / 주제를 바꿔야 함" 중 하나. 쉬운 말로.
사실 질문(Q5)은 네가 확실히 아는 것만 '맞음/틀림'으로 적고, 아니면 '확인 못 함'으로 둔다.
출력 형식: 맨 위 '## 결론'(그대로 써도 됨 / 고친 뒤 써야 함 / 주제를 바꿔야 함), 이어서 '## Q1'~'## Q8'.
[개요] ${OL} [설계도] ${BPC} [설계도 H절] ${BPH} [원본 문항] ${ORIG}`;
} else if (STEP === 'o2') { out = 'outline2.md'; need = '## 개요'; const OL = sect(RD('outline.md'), '## 개요'), RV = RD('outline-review.md');
  prompt = `너는 수능 국어 독서 영역 출제자다. [개요]는 네가 짠 개요이고, [검토]는 다른 검토자의 판정이다. 검토의 '고칠 것'마다 고치고, 고치지 않는 것은 이유를 적는다. 결론이 '주제를 바꿔야 함'이면 ${RECAST} 인물·칸 구성을 새로 정할 때도 개요 (1)~(10) 을 모두 다시 쓴다. 개요만 낸다. 지문·문항은 쓰지 않는다.
${LOCK}
${FACT}
출력 형식: '## 검토 대응'(Q1~Q8 한 줄씩), '## 개요'((1)~(10)).
[원본 문항] ${ORIG} [설계도] ${BP} [규칙] ${RULES} [개요] ${OL} [검토] ${RV}`;
} else if (STEP === 'w') { out = 'draft.md'; need = '## 지문'; const S = process.env.S_NAME; if (!S) throw new Error('S_NAME 필요'); const o2 = RD('outline2.md'); const OL = o2.slice(o2.lastIndexOf('## 개요')).trim();
  prompt = `너는 수능 국어 독서 영역 출제자다. [개요]대로 (가)(나) 지문과 〈보기〉 문항 하나를 쓴다. 개요에 없는 인물·사실은 더하지 않는다. 개요 (8)에서 불확실한 사실은 쓰지 않는다. (나) 사상가 문단은 같은 칸을 같은 순서로 쓴다. 지문은 〈보기〉의 판정 기준을 미리 정리하지 않고, 해석자끼리 편을 가르는 문장을 쓰지 않는다. 정답 짝 P의 목적은 한 문장에 쓰지 않는다. 지문은 공백 포함 1,900~2,300자. 발문은 '〈보기〉를 참고할 때, (가), (나)의 사상가에 대한 ${S}의 평가로 적절하지 않은 것은?' 정답 선지는 개요 (7)의 문법 꼴과 (9)의 조각을 그대로 지킨다. 나머지 네 선지는 '${S}는 ~했으므로, (가)/(나)의 ~가 ~한 것을 ~하겠군' 꼴로 단순하게, 판단 하나씩.
${LOCK}
${FACT}
출력 형식: '## 지문'((가), (나) 표시, 문단 사이 빈 줄 하나), '## 문항'(발문, 〈보기〉, ①~⑤), '## 정답'(번호 하나), '## 경쟁 선지'(번호와 두 줄), '## 분해표'(개요 (9)를 완성 선지 문장 기준으로 다시 적음)
[원본 문항] ${ORIG} [설계도] ${BP} [규칙] ${RULES} [개요] ${OL}`;
} else if (STEP === 'f') { out = 'final.md'; need = '## 지문'; const dr = RD('draft.md'); const g = h => { const m = dr.match(new RegExp(h + '\\s*\\n([\\s\\S]*?)(?=\\n## |$)')); if (!m) throw new Error(h + ' 없음'); return m[1].trim(); };
  prompt = `너는 수능 국어 독서 영역 출제자다. [지문]과 [문항]은 네가 쓴 것이고, [검사]는 다른 검사자의 결과, [구조 점검]은 정답·경쟁 선지 구조를 대조한 결과다. 문장 표현만 고친다. 인물·사실·칸 구성·정답 번호·선지 역할은 바꾸지 않는다. 검사가 정답 시비나 다른 풀이 길을 지적했으면 그것을 막는 표현을 고르고, 근거를 한 문장에 몰아 쓰지 않는다. 사실이 '틀림'·'과장'이면 범위를 좁히거나 뺀다. 고칠 것이 없으면 그대로 낸다.
${LOCK}
[구조 점검]에서 실패한 항목은 역할 문장을 바꾸지 않는 범위에서 근거 배치·표현으로 고친다.
출력 형식: '## 바꾼 곳'(바꾼 문장 전후, 이유 한 줄), '## 지문', '## 문항', '## 정답', '## 경쟁 선지', '## 분해표'(고친 문항 기준으로 다시 적음)
[규칙] ${RULES} [지문] ${g('## 지문')} [문항] ${g('## 문항')} [분해표(쓰기 판)] ${g('## 분해표')} [검사] ${RD('check.md')} [구조 점검] ${RD('struct-check.md')}`;
} else throw new Error('STEP 오류');
fs.writeFileSync(path.join(D, STEP + '-prompt.md'), prompt);
const t0 = Date.now(); console.log(`[${PAN}/${STEP}] 호출 중 (${MODEL}, ${EFFORT}) 누적 $${cum.toFixed(2)}`);
let dropped = null, res;
const client = new OpenAI({ maxRetries: 0, timeout: 60 * 60 * 1000 });
const call = opts => client.responses.stream({ model: MODEL, ...opts, input: [{ role: 'user', content: prompt }] }).finalResponse();
try { res = await call({ reasoning: { effort: EFFORT } }); }
catch (e) { if (e.status === 400 && /reasoning|effort|unsupported/i.test(String(e.message))) { dropped = `reasoning.effort (${String(e.message).slice(0, 160)})`; res = await call({}); } else { fs.writeFileSync(path.join(D, STEP + '-error.txt'), String(e.stack || e)); console.log('실패:', String(e.message).slice(0, 300)); process.exit(2); } }
fs.writeFileSync(path.join(D, out), res.output_text);
const up = path.join(D, 'usage.json'); const log = fs.existsSync(up) ? JSON.parse(fs.readFileSync(up, 'utf8')) : [];
const c = cost(MODEL, res.usage); log.push({ step: STEP, model: res.model, seconds: Math.round((Date.now() - t0) / 1000), optionDropped: dropped, costUSD: c, usage: res.usage }); fs.writeFileSync(up, JSON.stringify(log, null, 2));
console.log(`[${PAN}/${STEP}] 완료 ${Math.round((Date.now() - t0) / 1000)}초 $${c.toFixed(3)} (누적 $${(cum + c).toFixed(2)})`, JSON.stringify(res.usage));
if (!res.output_text.includes(need)) { fs.writeFileSync(path.join(D, STEP + '-FORMAT-FAIL.txt'), `${need} 없음`); console.log(`형식 실패: ${need} 없음 → 이 판 멈춤`); process.exit(4); }
