// jt6a (2026-12-04): jt4b/call.mjs 방식(responses.stream, reasoning effort high, maxRetries 0, 재시도 없음)으로 설계도 쓰기(c1)·검토(c2)·수정(c3)만 호출.
// 사용(저장소 루트): TGT=noja16|gongsi12 STEP=c1|c2|c3 node docs/experiments/set-pattern-2026-11-18/jt6/call.mjs
import fs from 'node:fs'; import path from 'node:path'; import { fileURLToPath } from 'node:url'; import { createRequire } from 'node:module';
const DIR = path.dirname(fileURLToPath(import.meta.url)); const require = createRequire(path.join(process.cwd(), 'package.json'));
let OpenAI; for (const p of ['openai', path.join(process.cwd(), 'packages/pipeline/node_modules/openai'), path.join(process.cwd(), 'packages/app/node_modules/openai')]) { try { OpenAI = require(p); OpenAI = OpenAI.default ?? OpenAI; break; } catch {} }
if (!OpenAI) throw new Error('openai 패키지를 찾지 못했습니다');
if (!process.env.OPENAI_API_KEY && fs.existsSync('.env')) for (const line of fs.readFileSync('.env', 'utf8').split('\n')) { const m = line.match(/^\s*([A-Z0-9_]+)\s*=\s*"?([^"\n]*)"?\s*$/); if (m && !process.env[m[1]]) process.env[m[1]] = m[2]; }
const TGT = process.env.TGT, STEP = process.env.STEP; if (!['noja16', 'gongsi12'].includes(TGT)) throw new Error('대상 오류');
const GENM = 'gpt-6.2-sol', REVM = 'gpt-6.1-sol', EFFORT = 'high'; const MODEL = STEP === 'c2' ? REVM : GENM;
const PRICE = { 'gpt-6.2-sol': [2, 10, 0.1], 'gpt-6.1-sol': [2, 10, 0.1] }; const CAP = 1, STOP_AT = Number(process.env.STOP_AT || 0.88);
const cost = (m, u) => { const p = PRICE[m]; const c = u?.input_tokens_details?.cached_tokens || 0; return ((u.input_tokens - c) * p[0] + c * p[2] + u.output_tokens * p[1]) / 1e6; };
let cum = 0; for (const t of ['noja16', 'gongsi12']) { const f = path.join(DIR, t, 'bp-api', 'usage.json'); if (fs.existsSync(f)) for (const e of JSON.parse(fs.readFileSync(f, 'utf8'))) cum += e.costUSD || 0; }
if (cum >= STOP_AT) { console.log(`누적 $${cum.toFixed(2)} >= $${STOP_AT}: 멈춤(상한 $${CAP})`); process.exit(3); }
const D = path.join(DIR, TGT, 'bp-api'); const R = f => fs.readFileSync(f, 'utf8').trim(); const ORIG = R(path.join(DIR, TGT, 'ORIG.txt')), RULES = R(path.join(DIR, TGT, 'RULES.txt'));
let prompt;
if (STEP === 'c1') prompt = R(path.join(D, 'prompt-c1.txt'));
else if (STEP === 'c2') prompt = `너는 수능 국어 독서 영역 출제 연구자다. [설계도]는 다른 연구자가 [원본 문항]을 보고 쓴 생성용 설계도다. 원본을 직접 풀어 보고, 고치지 말고 판정과 제안만 적는다. 질문마다 '통과 / 고칠 것' + 이유 두세 줄 + 고칠 것이면 제안 하나.
P1 정답·계산: 설계도가 적은 정답 번호·계산이 원본과 맞는가?
P2 거짓 자리: 정답의 거짓 자리와 '지우는 데 필요한 것'이 원본에서 실제로 그러한가? 더 정확한 자리가 있는가?
P3 미끼: 정답 착각이 자연스러운 이유가 원본 〈보기〉에서 실제로 작동하는 것인가? 빠진 미끼가 있는가?
P4 경쟁 선지: 고른 선지가 원본에서 가장 '맞는데 틀려 보이는' 선지인가? 실제 판단 종류가 겉모양이 아니라 학생이 내리는 판단으로 적혔는가?
P5 옮길 뼈대(F절): 주제를 바꿔도 남아야 할 것과 원본 고유의 것을 섞지 않았는가? 쌍둥이가 이 절만 보고 같은 짜임을 만들 수 있는가?
P6 지문 금지(D절): 쌍둥이가 쉬워지는 길(결론을 묶은 문장, 사슬 전체 예시 등)을 막았는가?
출력: '## 결론'(그대로 써도 됨 / 고친 뒤 써야 함), '## P1'~'## P6'.
[설계도] ${R(path.join(D, 'c1.md'))} [원본 문항] ${ORIG}`;
else if (STEP === 'c3') prompt = `[설계도]는 네가 쓴 것, [검토]는 다른 연구자의 판정이다. '고칠 것'마다 고치고, 고치지 않는 것은 이유를 한 줄 적는다. 원본을 다시 풀어 확인한다. 출력: '## 검토 대응'(P1~P6 한 줄씩), 이어서 A~I 절 전체.
[원본 문항] ${ORIG} [규칙] ${RULES} [설계도] ${R(path.join(D, 'c1.md'))} [검토] ${R(path.join(D, 'c2.md'))}`;
else throw new Error('STEP 오류');
fs.writeFileSync(path.join(D, 'prompt-' + STEP + '.txt'), prompt);
const t0 = Date.now(); console.log(`[${TGT}/${STEP}] 호출 중 (${MODEL}, ${EFFORT}) 누적 $${cum.toFixed(3)} 프롬프트 ${prompt.length}자`);
let dropped = null, res; const client = new OpenAI({ maxRetries: 0, timeout: 60 * 60 * 1000 });
const call = opts => client.responses.stream({ model: MODEL, ...opts, input: [{ role: 'user', content: prompt }] }).finalResponse();
try { res = await call({ reasoning: { effort: EFFORT } }); }
catch (e) { if (e.status === 400 && /reasoning|effort|unsupported/i.test(String(e.message))) { dropped = `reasoning.effort (${String(e.message).slice(0, 160)})`; res = await call({}); } else { fs.writeFileSync(path.join(D, STEP + '-error.txt'), String(e.stack || e)); console.log('실패:', String(e.message).slice(0, 300)); process.exit(2); } }
fs.writeFileSync(path.join(D, STEP + '.md'), res.output_text);
const up = path.join(D, 'usage.json'); const log = fs.existsSync(up) ? JSON.parse(fs.readFileSync(up, 'utf8')) : [];
const c = cost(MODEL, res.usage); log.push({ step: STEP, model: res.model, seconds: Math.round((Date.now() - t0) / 1000), optionDropped: dropped, costUSD: c, usage: res.usage }); fs.writeFileSync(up, JSON.stringify(log, null, 2));
console.log(`[${TGT}/${STEP}] 완료 ${Math.round((Date.now() - t0) / 1000)}초 $${c.toFixed(3)} (누적 $${(cum + c).toFixed(3)})`, JSON.stringify(res.usage));
const heads = STEP === 'c2' ? ['## 결론', '## P1', '## P6'] : ['## A.', '## B.', '## C.', '## D.', '## E.', '## F.', '## G.', '## H.', '## I.'];
const miss = heads.filter(h => !res.output_text.includes(h)); if (miss.length) { fs.writeFileSync(path.join(D, STEP + '-FORMAT-FAIL.txt'), '없음: ' + miss.join(' ')); console.log('형식 실패:', miss.join(' '), '→ 멈춤'); process.exit(4); }
