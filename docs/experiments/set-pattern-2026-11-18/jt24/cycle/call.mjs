// jt24 싸이클 (2026-12-11, 웹): jt23d 사본(장부 = 이 폴더 jt24/cycle, 1차 생성 장부와 따로). 합계 상한 $4·멈춤선 $3.8.
// jt23d (2026-12-10 밤, 웹): jt23c 사본(장부 = 이 폴더). 합계 상한 $4.5·멈춤선 $4.3. 제미나이 캐시 입력 토큰을 장부에 적고 캐시분은 입력값의 25%로 셈(보수적).
// jt23c (2026-12-10, 웹): jt23b 호출기 사본(장부 = 이 폴더). 합계 상한 $8·멈춤선 $7.7.
// jt23b (2026-12-10, 웹): jt23 호출기 사본(장부 = 이 폴더). 합계 상한 $7.5·멈춤선 $7.2.
// jt23 (2026-12-10, 웹): 맞붙이기 실험용 호출기. 회사 넷(솔·딥시크·제미나이·소넷)을 한 장부로 부른다.
// jt21/end/rwcall.mjs 의 장부·예약·상한 방식을 그대로 따른다. 장부 = 이 폴더의 cost-ledger.jsonl.
// 사용(저장소 루트): WHO=sol|deepseek|gemini|sonnet PAN=<갈래> NAME=<단계> EST=0.1 PROMPT=<파일> OUTFILE=<파일> node docs/experiments/set-pattern-2026-11-18/jt24/cycle/call.mjs
// 종료: 0 성공, 2 API 실패, 3 장부 멈춤선·합계 상한, 5 갈래 상한. MOCK=1 이면 API 없이 가짜 답(시험용).
import fs from 'node:fs'; import path from 'node:path'; import { fileURLToPath } from 'node:url'; import { createRequire } from 'node:module';
const DIR = path.dirname(fileURLToPath(import.meta.url)); const require = createRequire(path.join(process.cwd(), 'package.json'));
const { WHO, PAN, NAME, PROMPT, OUTFILE } = process.env; const EST = +(process.env.EST || 0.1);
if (!WHO || !PAN || !NAME || !PROMPT || !OUTFILE) throw new Error('환경 변수 부족');
if (fs.existsSync('.env')) for (const line of fs.readFileSync('.env', 'utf8').split('\n')) { const m = line.match(/^\s*([A-Z0-9_]+)\s*=\s*"?([^"\n]*)"?\s*$/); if (m && !process.env[m[1]]) process.env[m[1]] = m[2]; }
const MODELS = { sol: 'gpt-6.2-sol', deepseek: process.env.DS_MODEL || 'deepseek-v4-pro', gemini: process.env.GEMINI_MODEL || 'gemini-3.1-pro-preview', sonnet: 'claude-sonnet-5-5' };
// 100만 토큰당 [입력, 출력]. 딥시크는 붐비는 시간 값(한산할 때의 2배)으로 잡아 상한을 넉넉히 지킨다.
const PRICE = { sol: [2, 10], deepseek: [1.32, 3.96], gemini: [2, 12], sonnet: [2, 10] };
const MODEL = MODELS[WHO]; if (!MODEL) throw new Error('WHO 는 sol|deepseek|gemini|sonnet');
const CAP = +(process.env.CAP || 4), STOP_AT = +(process.env.STOP_AT || 3.8), PANCAP = +(process.env.PANCAP || 2.6);
const LEDGER = path.join(DIR, 'cost-ledger.jsonl'), RES = path.join(DIR, 'cost-reserved.json'), LK = path.join(DIR, 'ledger.lockdir');
const ledger = () => fs.existsSync(LEDGER) ? fs.readFileSync(LEDGER, 'utf8').split('\n').filter(Boolean).map(l => JSON.parse(l)) : [];
const sum = a => a.reduce((x, r) => x + (r.costUSD || 0), 0);
const sleep = ms => Atomics.wait(new Int32Array(new SharedArrayBuffer(4)), 0, 0, ms);
function locked(fn) { for (let i = 0; ; i++) { try { fs.mkdirSync(LK); break; } catch { if (i > 600) throw new Error('장부 잠금 대기 초과'); sleep(100); } } try { return fn(); } finally { fs.rmdirSync(LK); } }
const reserved = () => fs.existsSync(RES) ? JSON.parse(fs.readFileSync(RES, 'utf8')) : {};
const KEY = `${PAN}/${NAME}/${process.pid}`;
const prompt = fs.readFileSync(PROMPT, 'utf8');
const refuse = locked(() => { const L = ledger(), res = reserved(); const tot = sum(L), pend = Object.values(res).reduce((a, r) => a + r.est, 0);
  const pan = sum(L.filter(r => r.pan === PAN)) + Object.entries(res).filter(([k]) => k.startsWith(PAN + '/')).reduce((a, [, r]) => a + r.est, 0);
  if (tot >= STOP_AT || tot + pend + EST > CAP) return [3, `장부 멈춤: 누적 $${tot.toFixed(3)} + 진행 $${pend.toFixed(2)} + 예상 $${EST}`];
  if (pan + EST > PANCAP) return [5, `갈래 상한: 누적 $${pan.toFixed(3)} + 예상 $${EST} > $${PANCAP}`];
  res[KEY] = { pan: PAN, est: EST }; fs.writeFileSync(RES, JSON.stringify(res)); return null; });
if (refuse) { console.log(refuse[1]); process.exit(refuse[0]); }
const release = () => locked(() => { const res = reserved(); delete res[KEY]; fs.writeFileSync(RES, JSON.stringify(res)); });
const fail = e => { release(); fs.writeFileSync(OUTFILE + '.error.txt', String(e.stack || e)); console.log('실패:', String(e.message).slice(0, 300)); process.exit(2); };
const loadOpenAI = () => { for (const p of ['openai', path.join(process.cwd(), 'packages/pipeline/node_modules/openai')]) { try { const m = require(p); return m.default ?? m; } catch {} } throw new Error('openai 패키지 없음'); };
const t0 = Date.now(); console.log(`[${PAN}/${NAME}] 호출 중 (${WHO}: ${MODEL})`);
let text = '', inTok = 0, outTok = 0, cachedTok = 0, model = MODEL, note = null;
try {
  if (process.env.MOCK) { text = (await import(path.join(DIR, 'mock.mjs'))).default(NAME, prompt); inTok = 1000; outTok = 500; }
  else if (WHO === 'sol') {
    const OpenAI = loadOpenAI(); const c = new OpenAI({ maxRetries: 1, timeout: 60 * 60 * 1000 });
    const r = await c.responses.stream({ model: MODEL, reasoning: { effort: 'high' }, input: [{ role: 'user', content: prompt }] }).finalResponse();
    text = r.output_text; inTok = r.usage.input_tokens; outTok = r.usage.output_tokens; model = r.model;
  } else if (WHO === 'deepseek' || WHO === 'gemini') {
    const OpenAI = loadOpenAI();
    const c = WHO === 'deepseek' ? new OpenAI({ apiKey: process.env.DEEPSEEK_API_KEY, baseURL: 'https://api.deepseek.com', maxRetries: 1, timeout: 30 * 60 * 1000 })
                                 : new OpenAI({ apiKey: process.env.GEMINI_API_KEY, baseURL: 'https://generativelanguage.googleapis.com/v1beta/openai/', maxRetries: 1, timeout: 30 * 60 * 1000 });
    const body = { model: MODEL, messages: [{ role: 'user', content: prompt }] };
    if (WHO === 'gemini') body.reasoning_effort = process.env.GEMINI_EFFORT || 'medium';
    let r; try { r = await c.chat.completions.create(body); }
    catch (e) { if (e.status === 400 && body.reasoning_effort) { note = 'reasoning_effort 뺌: ' + String(e.message).slice(0, 120); delete body.reasoning_effort; r = await c.chat.completions.create(body); } else throw e; }
    text = r.choices[0].message.content || ''; inTok = r.usage.prompt_tokens; cachedTok = (r.usage.prompt_tokens_details && r.usage.prompt_tokens_details.cached_tokens) || 0; outTok = (r.usage.total_tokens || 0) - r.usage.prompt_tokens; if (outTok <= 0) outTok = r.usage.completion_tokens; model = r.model || MODEL;
    if (r.choices[0].finish_reason === 'length') note = (note ? note + '; ' : '') + '출력 길이 한도에서 잘림';
  } else {
    const m = require('@anthropic-ai/sdk'); const Anthropic = m.default ?? m; const c = new Anthropic({ maxRetries: 1, timeout: 30 * 60 * 1000 });
    // 공정한 비교를 위해 같은 모델만 쓴다(다른 모델로 넘기는 대체 설정은 켜지 않음).
    const r = await c.messages.stream({ model: MODEL, max_tokens: 64000, thinking: { type: 'adaptive' }, messages: [{ role: 'user', content: prompt }] }).finalMessage();
    text = r.content.filter(b => b.type === 'text').map(b => b.text).join('\n'); inTok = r.usage.input_tokens; outTok = r.usage.output_tokens; model = r.model;
    if (r.stop_reason === 'max_tokens') note = '출력 길이 한도에서 잘림';
  }
} catch (e) { fail(e); }
if (!text.trim()) fail(new Error('빈 답'));
const CUT = !!(note && note.includes('잘림'));  // 12-11 수리: 잘린 답은 결과 파일로 저장하지 않음(다음 실행 때 다시 부름)
fs.writeFileSync(CUT ? OUTFILE.replace(/\.md$/, '') + '.cut.md' : OUTFILE, text);
const cost = ((inTok - cachedTok) * PRICE[WHO][0] + cachedTok * PRICE[WHO][0] * 0.25 + outTok * PRICE[WHO][1]) / 1e6 * (process.env.MOCK ? 0 : 1);
locked(() => { fs.appendFileSync(LEDGER, JSON.stringify({ time: new Date().toISOString(), who: WHO, pan: PAN, step: NAME, model, seconds: Math.round((Date.now() - t0) / 1000), note, input_tokens: inTok, cached_tokens: cachedTok, output_tokens: outTok, costUSD: cost }) + '\n'); const r = reserved(); delete r[KEY]; fs.writeFileSync(RES, JSON.stringify(r)); });
console.log(`[${PAN}/${NAME}] 완료 ${Math.round((Date.now() - t0) / 1000)}초 $${cost.toFixed(3)} (누적 $${sum(ledger()).toFixed(2)})${note ? ' ※' + note : ''}`);
if (CUT) process.exit(6);
