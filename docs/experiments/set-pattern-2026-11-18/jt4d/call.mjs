// jt4d (2026-12-03): jt4c/call.mjs 복사. 단계 rev(R팔 응집 수정)·w(S팔 줄거리 먼저 쓰기)·f(S팔 응집 수정). 쓰기(w)·표현 수정(f) 단계만, 지문 고정. 원 주석(jt4b): jt3/call.mjs 복사 후 프롬프트(공시 12 법: 개요 (1)~(10), Q1~Q8, LOCK·FACT, 분해표)만 바꿈. 생성 gpt-6.2-sol, 개요 검토 gpt-6.1-sol.
// 옵션은 noja1/gen.mjs 와 같음(responses.stream, reasoning effort high, maxRetries 0, 타임아웃 60분, 재시도 없음).
// 모델이 받지 않는 옵션이 있으면 그 옵션만 빼고 한 번 다시 부르며(거부된 호출은 과금 없음) usage.json 의 optionDropped 에 적는다.
// 사용(저장소 루트): PAN=K1r STEP=rev | PAN=S1 STEP=w|f node docs/experiments/set-pattern-2026-11-18/jt2/call.mjs   (w 단계는 S_NAME=루터 처럼 〈보기〉 인물 이름 필요)
import fs from 'node:fs'; import path from 'node:path'; import { fileURLToPath } from 'node:url'; import { createRequire } from 'node:module';
const DIR = path.dirname(fileURLToPath(import.meta.url)); const require = createRequire(path.join(process.cwd(), 'package.json'));
let OpenAI; for (const p of ['openai', path.join(process.cwd(), 'packages/pipeline/node_modules/openai'), path.join(process.cwd(), 'packages/app/node_modules/openai')]) { try { OpenAI = require(p); OpenAI = OpenAI.default ?? OpenAI; break; } catch {} }
if (!OpenAI) throw new Error('openai 패키지를 찾지 못했습니다');
if (!process.env.OPENAI_API_KEY && fs.existsSync('.env')) for (const line of fs.readFileSync('.env', 'utf8').split('\n')) { const m = line.match(/^\s*([A-Z0-9_]+)\s*=\s*"?([^"\n]*)"?\s*$/); if (m && !process.env[m[1]]) process.env[m[1]] = m[2]; }
const PAN = process.env.PAN, STEP = process.env.STEP; const GEN = 'SOL'; if (!['K1r', 'K2r', 'S1', 'S2'].includes(PAN)) throw new Error('판 이름 오류');
const MODELS = { SOL: 'gpt-6.2-sol', ASTRA: 'gpt-6.2-astra' }, REVIEW_MODEL = 'gpt-6.1-sol', EFFORT = 'high';
const PRICE = { 'gpt-6.2-sol': [2, 10, 0.1], 'gpt-6.1-sol': [2, 10, 0.1], 'gpt-6.2-astra': [8, 40, 0.4] }; // $/1M: 입력, 출력, 캐시 입력 (공식 표준 요금표)
const MODEL = MODELS[GEN]; if (!MODEL) throw new Error('판 이름 오류');
const CAP = 1.2, STOP_AT = Number(process.env.STOP_AT || 1.14);
const cost = (m, u) => { const p = PRICE[m] || [0, 0, 0]; const c = u?.input_tokens_details?.cached_tokens || 0; return ((u.input_tokens - c) * p[0] + c * p[2] + u.output_tokens * p[1]) / 1e6; };
let cum = 0; for (const d of fs.readdirSync(DIR)) { const f = path.join(DIR, d, 'usage.json'); if (fs.existsSync(f)) for (const e of JSON.parse(fs.readFileSync(f, 'utf8'))) cum += e.costUSD || 0; }
if (cum >= STOP_AT) { console.log(`누적 $${cum.toFixed(2)} >= $${STOP_AT}: 멈춤(상한 $${CAP})`); process.exit(3); }
const R = n => fs.readFileSync(path.join(DIR, n), 'utf8').trim(); const RULES = R('RULES.txt'), BP = R('BP.txt'), ORIG = R('ORIG.txt'), PASSAGE = R('PASSAGE.txt'), OUTLINE = R('OUTLINE.txt'), RULES8 = R('RULES8.txt');
const D = path.join(DIR, PAN); fs.mkdirSync(D, { recursive: true }); const RD = f => fs.readFileSync(path.join(D, f), 'utf8').trim();
let prompt, out, need;
const SECT = (dr, h) => { const m = dr.match(new RegExp(h + '\\s*\\n([\\s\\S]*?)(?=\\n## |$)')); if (!m) throw new Error(h + ' 없음'); return m[1].trim(); };
const REV = `너는 수능 국어 출제자다. 아래 〈보기〉를 고등학생이 한 번 읽고 상황을 따라갈 수 있는 짧은 이야기로 고친다. [응집 점검]이 지적한 것을 모두 고친다.
해야 할 것: 사람·회사는 처음 나올 때 정체, 다른 인물과의 관계, 이 장면에 있는 까닭을 함께 쓴다. 모든 행동에 그럴 만한 까닭이 보이게 한다(판정 재료가 아닌 까닭은 반 문장으로 짧게). 따옴표 대사는 쓰지 않고, 제안·약정·기준은 서술로 쓴다. 한 낱말은 한 뜻으로만 쓴다. 판정 재료가 되는 사실은 한 문장에 하나. 장소·직업·물건은 평범하게.
하지 말 것: [사건표]의 사건을 빼거나 새 사건을 더하지 않는다(인물 소개·까닭은 사건이 아니다). 어느 선지의 정오를 바꾸는 사실을 더하거나 빼지 않는다. 경쟁 선지(②)가 묻는 인과 판단을 〈보기〉가 대신 말해 주지 않게, A의 행동과 그 까닭을 '~어서', '~때문에'로 잇지 않는다. 지문 판정 낱말(기망, 제3자, 취소, 착오 등)을 쓰지 않는다. 지문은 바꾸지 않는다. 선지는 〈보기〉에서 바뀐 이름·표현에 맞추는 것 말고는 바꾸지 않는다.
길이는 원본 〈보기〉(약 315자)의 1.3배(약 410자)까지, 문장 수 제한 없음.
출력: '## 바꾼 곳'(줄마다 무엇을 왜), '## 문항', '## 정답', '## 경쟁 선지', '## 분해표', '## 사건표', '## 크기'`;
if (STEP === 'w') { out = 'draft.md'; need = '## 줄거리';
  prompt = `〈보기〉를 쓰기 전에 '## 줄거리'를 먼저 쓴다. 세 줄로, 누가 누구와 어떤 관계이고, 왜 이 거래에 들어왔고, 무엇을 했는지. 모든 인물은 줄거리에서 다른 인물과의 관계와 까닭을 가진다. 선지에 필요한 사람이라도 줄거리에 까닭이 없으면 만들지 말고 다른 인물로 그 역할을 맡긴다. 그 다음 줄거리대로 〈보기〉를 쓴다. 규칙 8-10을 지킨다: 따옴표 대사 금지, 한 낱말 한 뜻, 판정 재료 사실은 한 문장에 하나, 평범한 장소·직업.
너는 수능 국어 독서 영역 출제자다. [지문]은 이미 확정된 지문이다. 지문은 한 글자도 바꾸지 않는다. [개요]대로 이 지문에 붙일 〈보기〉 문항 하나를 새로 쓴다. 정답·경쟁 선지의 역할 문장과 거짓 자리, 거짓을 지우는 데 필요한 것(지문만 / 〈보기〉만 / 둘 다)은 개요 (9)와 설계도 H절 그대로 지킨다. 경쟁 선지는 설계도 H절의 실제 판단(그 사정이 결정에 영향을 주었는가)을 요구해야 한다.
〈보기〉는 등장인물 4명, 사건 6~10개(행위 주체 하나의 행동·인지 하나를 사건 하나로 센다; 인물 소개와 까닭은 세지 않는다), 공백 포함 410자까지, 문장 수 제한 없음. 모든 사건은 적어도 한 선지가 쓴다. 규칙 8-8대로 쓴다: 사람·회사·물건은 처음 나올 때 정체와 함께, 한 문장에 행동 하나, 꾸밈말은 한 명사 앞에 두 겹까지, 조건이 둘이면 두 문장. 지문 판정 낱말(예: 기망, 제3자, 취소, 착오)은 〈보기〉에 쓰지 않는다.
발문은 '윗글을 바탕으로 〈보기〉를 이해한 내용으로 적절하지 않은 것은?' 정답 선지는 개요 (7)의 문법 꼴. 나머지 네 선지는 판단 하나씩, 단순하게, 서로 다른 판단.
출력 형식: '## 줄거리', '## 문항'(발문, 〈보기〉, ①~⑤), '## 정답', '## 경쟁 선지'(번호와 두 줄), '## 분해표'(정답·경쟁 선지: 조각·출처·참거짓·역할 문장·거짓 자리·지우는 데 필요한 것), '## 사건표'(〈보기〉 사건마다 번호·행위 주체·행동, 쓰는 선지 번호), '## 크기'(인물 수, 사건 수, 문장 수, 글자 수)
[지문] ${PASSAGE} [개요] ${OUTLINE} [원본 문항] ${ORIG} [설계도] ${BP} [규칙] ${RULES}`;
} else if (STEP === 'rev') { out = 'revised.md'; need = '## 문항'; const dr = RD('base.md'); const g = h => SECT(dr, h);
  prompt = `${REV}
[규칙 8-8~8-10] ${RULES8} [지문(수정 금지)] ${PASSAGE} [문항] ${g('## 문항')} [정답] ${g('## 정답')} [경쟁 선지] ${g('## 경쟁 선지')} [분해표] ${g('## 분해표')} [사건표] ${g('## 사건표')} [응집 점검] ${RD('cohesion-before.md')}`;
} else if (STEP === 'f') { out = 'final.md'; need = '## 문항'; const dr = RD('draft.md'); const g = h => SECT(dr, h);
  prompt = `${REV}
[규칙 8-8~8-10] ${RULES8} [지문(수정 금지)] ${PASSAGE} [줄거리] ${g('## 줄거리')} [문항] ${g('## 문항')} [정답] ${g('## 정답')} [경쟁 선지] ${g('## 경쟁 선지')} [분해표] ${g('## 분해표')} [사건표] ${g('## 사건표')} [응집 점검] ${RD('cohesion.md')} [크기 점검] ${RD('size.md')} [검사] ${RD('check.md')} [구조 점검] ${RD('struct-check.md')}`;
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
if (!res.output_text.includes(need) || !res.output_text.includes('## 문항')) { fs.writeFileSync(path.join(D, STEP + '-FORMAT-FAIL.txt'), `${need} 없음`); console.log(`형식 실패: ${need} 없음 → 이 판 멈춤`); process.exit(4); }
