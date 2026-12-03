// jt4b (2026-12-03): jt4/call.mjs 복사(개요 (6)(10)·검토 Q4 Q7 문구만 바꿈); 원 주석: jt3/call.mjs 복사 후 프롬프트(공시 12 법: 개요 (1)~(10), Q1~Q8, LOCK·FACT, 분해표)만 바꿈. 생성 gpt-6.2-sol, 개요 검토 gpt-6.1-sol.
// 옵션은 noja1/gen.mjs 와 같음(responses.stream, reasoning effort high, maxRetries 0, 타임아웃 60분, 재시도 없음).
// 모델이 받지 않는 옵션이 있으면 그 옵션만 빼고 한 번 다시 부르며(거부된 호출은 과금 없음) usage.json 의 optionDropped 에 적는다.
// 사용(저장소 루트): PAN=L1b STEP=o|r|o2|w|f node docs/experiments/set-pattern-2026-11-18/jt2/call.mjs   (w 단계는 S_NAME=루터 처럼 〈보기〉 인물 이름 필요)
import fs from 'node:fs'; import path from 'node:path'; import { fileURLToPath } from 'node:url'; import { createRequire } from 'node:module';
const DIR = path.dirname(fileURLToPath(import.meta.url)); const require = createRequire(path.join(process.cwd(), 'package.json'));
let OpenAI; for (const p of ['openai', path.join(process.cwd(), 'packages/pipeline/node_modules/openai'), path.join(process.cwd(), 'packages/app/node_modules/openai')]) { try { OpenAI = require(p); OpenAI = OpenAI.default ?? OpenAI; break; } catch {} }
if (!OpenAI) throw new Error('openai 패키지를 찾지 못했습니다');
if (!process.env.OPENAI_API_KEY && fs.existsSync('.env')) for (const line of fs.readFileSync('.env', 'utf8').split('\n')) { const m = line.match(/^\s*([A-Z0-9_]+)\s*=\s*"?([^"\n]*)"?\s*$/); if (m && !process.env[m[1]]) process.env[m[1]] = m[2]; }
const PAN = process.env.PAN, STEP = process.env.STEP; const GEN = 'SOL'; if (!['L1b', 'L2b'].includes(PAN)) throw new Error('판 이름 오류');
const MODELS = { SOL: 'gpt-6.2-sol', ASTRA: 'gpt-6.2-astra' }, REVIEW_MODEL = 'gpt-6.1-sol', EFFORT = 'high';
const PRICE = { 'gpt-6.2-sol': [2, 10, 0.1], 'gpt-6.1-sol': [2, 10, 0.1], 'gpt-6.2-astra': [8, 40, 0.4] }; // $/1M: 입력, 출력, 캐시 입력 (공식 표준 요금표)
const MODEL = STEP === 'r' ? REVIEW_MODEL : MODELS[GEN]; if (!MODEL) throw new Error('판 이름 오류');
const CAP = 2, STOP_AT = Number(process.env.STOP_AT || 1.9);
const cost = (m, u) => { const p = PRICE[m] || [0, 0, 0]; const c = u?.input_tokens_details?.cached_tokens || 0; return ((u.input_tokens - c) * p[0] + c * p[2] + u.output_tokens * p[1]) / 1e6; };
let cum = 0; for (const d of fs.readdirSync(DIR)) { const f = path.join(DIR, d, 'usage.json'); if (fs.existsSync(f)) for (const e of JSON.parse(fs.readFileSync(f, 'utf8'))) cum += e.costUSD || 0; }
if (cum >= STOP_AT) { console.log(`누적 $${cum.toFixed(2)} >= $${STOP_AT}: 멈춤(상한 $${CAP})`); process.exit(3); }
const R = n => fs.readFileSync(path.join(DIR, n), 'utf8').trim(); const RULES = R('RULES.txt'), BP = R('BP.txt'), BPC = R('BP-BCFGH.txt'), ORIG = R('ORIG.txt');
const D = path.join(DIR, PAN); fs.mkdirSync(D, { recursive: true }); const RD = f => fs.readFileSync(path.join(D, f), 'utf8').trim();
const sect = (t, h) => { const i = t.indexOf(h); if (i < 0) throw new Error(h + ' 없음'); return t.slice(i).trim(); };
const TOPIC = PAN === 'L1b' ? '민사·소비자 법 제도 가운데 하나. 공시·증권 제도는 쓰지 않는다. 제도는 네가 고른다.' : '공법·행정·형사 법 제도 가운데 하나. 공시·증권 제도는 쓰지 않는다. 제도는 네가 고른다.';
const FACT = "확인 못 한 법 조항·요건은 쓰지 않는다. 그 사실이 필요한 칸은 네가 확실히 아는 다른 조항·요건으로 바꾸거나 그 문장을 뺀다. 실제 법과 다르게 단순화했다면 지문에 실제 법이라고 쓰지 않을 범위로 줄인다. '보류', '확인 필요' 같은 표시를 남기거나 쓰기를 거절하지 않는다.";
const LOCK = "정답과 경쟁 선지의 역할 문장과 거짓 자리(개요 (9))는 설계도 H절 원본과 같아야 한다. 검토 지적이나 검사 결과를 반영할 때 역할 문장, 거짓 자리, 거짓을 지우는 데 필요한 것(지문만 / 〈보기〉만 / 둘 다), 정답·경쟁 선지 번호는 바꾸지 않는다. 너무 쉽다는 지적은 근거를 흩거나, 판정 기준을 미리 말하는 문장을 빼거나, 〈보기〉를 행동·직함으로만 쓰는 방식으로 고친다.";
let prompt, out, need;
if (STEP === 'o') { out = 'outline.md'; need = '## 개요';
  prompt = `너는 수능 국어 독서 영역 출제자다. [원본 문항]은 수능 기출이고, [설계도]는 이 문항의 정답이 어떻게 만들어졌는지, 원문 짜임(G절), 정답·경쟁 선지 분해(H절)다. [규칙]을 지킨다. 주제는 다음과 같다: ${TOPIC}
지금은 지문과 문항을 쓰지 않는다. 쓰기 전에 개요만 짠다. 개요에는 다음을 모두 넣는다.
(1) 제도와 짝: 고른 제도, 행동은 같고 관계 하나만 다른 두 규정(짝)과 그 관계 축, 예외 문장 하나, 1단 적용 선지용 규정 2~3개(서로 다른 문단). 왜 이 제도가 설계도 F절 1~3을 만족하는지.
(2) 원문 칸 대응표: 원문 문단 역할(G절)마다 쌍둥이 문단이 무엇을 쓰는지, 문단마다 '원칙 + 예외 또는 구별' 한 쌍. 앞 문단 개념이 뒤 문단 조건이 되는 흐름 한 줄.
(3) 〈보기〉 계획: 인물 3~4명(직함), 시점 2~3개, 정보·행위가 건너가는 행동, 지문 판정 낱말을 쓰지 않는 방법, 미끼(정답 착각이 자연스러운 이유). 원본 〈보기〉 크기 안.
(4) 사실-선지 표: 선지 ①~⑤ 마다 쓰는 지문 칸, 쓰는 〈보기〉 사실, 판정(적절/부적절), 깊이. 정답·경쟁 선지 표시. 〈보기〉 사실이 남김없이 선지에 나뉘어 쓰이는지.
(5) 정답 설계: 틀린 분류(원본의 '차수 한 칸 밀기'에 해당하는 착각), 그 분류가 거짓인 이유, 배정에 필요한 과정(〈보기〉 직함·흐름 → 지문 범주 → 규정), 정답 시비 위험과 막는 문장.
(6) 경쟁 선지 설계: 설계도 H절이 적은 경쟁 선지의 **실제 판단 종류**(겉모양이 아니라 학생이 내리는 판단)를 네 제도에서 무엇으로 옮기는지. 겉으로는 위반(또는 짝의 다른 쪽)처럼 보이는 행동, 그 판단이 〈보기〉 과정을 따라가야만 내려지는 방법, 사건 순서·날짜 비교만으로는 답이 나오지 않는 이유, 경쟁 선지 판정이 정답 판정을 대신하지 않는 이유.
(7) 정답 선지 초안 한 문장. 원본 정답과 같은 문법 꼴: '〈보기〉 행동 F한 것은 [틀린 분류]한 것이므로 [틀린 규정 이름]에 해당하겠군'. 규정이 걸리는 조건을 풀어 쓰지 않고 규정 이름만.
(8) 확인할 사실 목록: 법 조항·요건 단정마다 근거와 확실도(확실 / 대체로 / 불확실).
(9) 정답·경쟁 선지 분해표: 두 선지마다 조각 명제 · 출처(지문 몇째 문단 / 〈보기〉) · 참/거짓 · 역할 문장 · 거짓 자리 · 그 거짓을 지우는 데 필요한 것(지문만 / 〈보기〉만 / 둘 다). 설계도 H절 원본과 나란히 적고 같은지 한 줄로 밝힌다.
(10) 나머지 세 선지: 각각 실제로 써야 하는 지문·〈보기〉 정보 한 줄, 선지 문장만으로 답이 나오지 않는 이유 한 줄, 그 선지가 묻는 판단 한 줄. 다섯 선지가 묻는 판단이 서로 겹치지 않음을 표로 보인다.
출력 형식: '## 개요' 아래 (1)~(10) 절.
${FACT}
[원본 문항] ${ORIG} [설계도] ${BP} [규칙] ${RULES}`;
} else if (STEP === 'r') { out = 'outline-review.md'; need = '## 결론'; const OL = sect(RD('outline.md'), '## 개요');
  prompt = `너는 수능 국어 독서 영역 문항 검토자다. 아래 [개요]는 다른 출제자가 지문을 쓰기 전에 짠 개요다. 개요를 고치지 말고 판정과 제안만 적는다. 질문마다 '통과 / 고칠 것 / 판단 못 함'과 이유 두세 줄, 고칠 것이면 제안 하나.
Q1 짝: 두 규정이 행동은 같고 관계 하나만 다른가? 학생이 〈보기〉 과정을 따라가야 어느 쪽인지 정해지는가?
Q2 정답 거짓 자리: 정답의 거짓이 설계도 H절처럼 분류 조각 하나에 있고, 그 거짓을 지우려면 〈보기〉와 지문이 둘 다 필요한가? 지문만으로, 또는 〈보기〉만으로 지워지지 않는가?
Q3 미끼: 틀린 분류가 처음 읽을 때 그럴듯한가(〈보기〉 미끼가 실제로 작동하는가)? 정답 시비 위험은 없는가?
Q4 경쟁 선지: 설계도 H절의 실제 판단 종류와 같은 종류의 판단을 요구하는가? 사건 순서·날짜 비교만으로 풀리지 않는가? 〈보기〉가 예외를 한 문장으로 말해 주지 않는가? 경쟁 선지 판정만으로 정답 정오가 드러나지 않는가?
Q5 사실: 개요의 법 조항·요건이 맞는가? 맞음 / 과장·단순화 / 틀림 / 확인 못 함. 네가 확실히 아는 것만 '맞음/틀림'.
Q6 짜임: 원본 G절(한 편 다섯 문단, 제도 흐름 하나, 문단마다 원칙+예외)과 맞는가? 나열로 읽힐 문단이 있는가?
Q7 나머지 셋: 각 선지가 특정 지문·〈보기〉 정보를 실제로 써야 판정되는가? 상식이나 선지 문장만으로 풀리지 않는가? 다섯 선지 가운데 같은 판단(같은 기준·같은 비교)을 묻는 둘이 있는가?
Q8 분해표: 개요 (9)의 정답·경쟁 선지 역할 문장과 거짓 자리가 설계도 H절과 같은가?
출력 형식: 맨 위 '## 결론'(그대로 써도 됨 / 고친 뒤 써야 함 / 주제를 바꿔야 함), 이어서 '## Q1'~'## Q8'.
[개요] ${OL} [설계도] ${BPC} [원본 문항] ${ORIG}`;
} else if (STEP === 'o2') { out = 'outline2.md'; need = '## 개요'; const OL = sect(RD('outline.md'), '## 개요'), RV = RD('outline-review.md');
  prompt = `너는 수능 국어 독서 영역 출제자다. [개요]는 네가 짠 개요이고, [검토]는 다른 검토자의 판정이다. 검토의 '고칠 것'마다 고치고, 고치지 않는 것은 이유를 적는다. 결론이 '주제를 바꿔야 함'이면 ${TOPIC} 범위 안에서 제도를 바꿔도 되지만, 정답·경쟁 선지의 역할과 거짓 자리는 바꾸지 않고 개요 (1)~(10)을 모두 다시 쓴다. 개요만 낸다.
${LOCK} ${FACT}
출력 형식: '## 검토 대응'(Q1~Q8 한 줄씩), '## 개요'((1)~(10)).
[원본 문항] ${ORIG} [설계도] ${BP} [규칙] ${RULES} [개요] ${OL} [검토] ${RV}`;
} else if (STEP === 'w') { out = 'draft.md'; need = '## 지문'; const o2 = RD('outline2.md'); const OL = o2.slice(o2.lastIndexOf('## 개요')).trim();
  prompt = `너는 수능 국어 독서 영역 출제자다. [개요]대로 지문 한 편(다섯 문단)과 〈보기〉 문항 하나를 쓴다. 개요에 없는 제도·사실은 더하지 않는다. 문단마다 '원칙 + 예외 또는 구별' 한 쌍. 지문에 정보·행위가 사람을 건너가는 예시를 쓰지 않고, 결론을 미리 묶은 문장('~에게서 받은 사람은 ~이다')을 쓰지 않는다. 〈보기〉는 직함과 행동으로만 쓰고 지문 판정 낱말을 쓰지 않는다. 지문은 공백 포함 1,400~1,800자. 발문은 '윗글을 바탕으로 〈보기〉를 이해한 내용으로 적절하지 않은 것은?' 정답 선지는 개요 (7)의 문법 꼴과 (9)의 조각을 그대로 지킨다. 나머지 네 선지는 판단 하나씩, 단순하게.
${LOCK} ${FACT}
출력 형식: '## 지문'(문단 사이 빈 줄 하나), '## 문항'(발문, 〈보기〉, ①~⑤), '## 정답'(번호 하나), '## 경쟁 선지'(번호와 두 줄), '## 분해표'(개요 (9)를 완성 선지 문장 기준으로 다시 적음)
[원본 문항] ${ORIG} [설계도] ${BP} [규칙] ${RULES} [개요] ${OL}`;
} else if (STEP === 'f') { out = 'final.md'; need = '## 지문'; const dr = RD('draft.md'); const g = h => { const m = dr.match(new RegExp(h + '\\s*\\n([\\s\\S]*?)(?=\\n## |$)')); if (!m) throw new Error(h + ' 없음'); return m[1].trim(); };
  prompt = `너는 수능 국어 독서 영역 출제자다. [지문]과 [문항]은 네가 쓴 것이고, [검사]와 [구조 점검]은 다른 검사자의 결과다. 문장 표현만 고친다. 제도·사실·칸 구성·정답 번호·선지 역할은 바꾸지 않는다. 검사가 정답 시비나 다른 풀이 길을 지적했으면 그것을 막는 표현을 고르고, 근거를 한 문장에 몰아 쓰지 않는다. 사실이 '틀림'·'과장'이면 범위를 좁히거나 뺀다. 구조 점검에서 실패한 항목은 역할 문장·거짓 자리를 바꾸지 않는 범위에서 근거 배치·표현으로 고친다. 고칠 것이 없으면 그대로 낸다.
${LOCK}
출력 형식: '## 바꾼 곳'(바꾼 문장 전후, 이유 한 줄), '## 지문', '## 문항', '## 정답', '## 경쟁 선지', '## 분해표'
[규칙] ${RULES} [지문] ${g('## 지문')} [문항] ${g('## 문항')} [분해표] ${g('## 분해표')} [검사] ${RD('check.md')} [구조 점검] ${RD('struct-check.md')}`;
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
