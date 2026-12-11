// jt22: jt21/end/rwcall.mjs 그대로 복사(장부 = jt22/end/). ← jt21 끝 단계 (2026-12-09 밤, 웹): jt20/rwcall.mjs 복사, 상한은 환경 변수(기본 CAP 3.0, STOP_AT 2.8, 판·회당 PANCAP 1.0), 장부 = 이 폴더(jt21/end/)의 cost-ledger.jsonl. 이전 설명: jt20: jt17/rwcall.mjs 복사. (jt17: jt16d 복사, 장부 이 폴더) jt16c 설명: 장부·상한만 jt16 과 다름. 원래 설명: jt16 (2026-12-08): 전체 의도·통째로 다시 쓰기를 부르는 API 호출기. jt15/call.mjs 의 장부·예약·상한 방식을 따른다.
// 사용(저장소 루트): PAN=GS12-v1 NAME=intent1 EST=0.12 PROMPT=<프롬프트 파일> OUTFILE=<출력 파일> node docs/experiments/set-pattern-2026-11-18/jt16/rwcall.mjs
// 종료: 0 성공, 2 API 실패, 3 장부 멈춤선($6.8)·합계 상한($7), 5 판당 상한($1.2)
import fs from 'node:fs'; import path from 'node:path'; import { fileURLToPath } from 'node:url'; import { createRequire } from 'node:module';
const DIR = path.dirname(fileURLToPath(import.meta.url)); const require = createRequire(path.join(process.cwd(), 'package.json'));
const { PAN, NAME, PROMPT, OUTFILE } = process.env; const EST = +(process.env.EST || 0.2);
if (!PAN || !NAME || !PROMPT || !OUTFILE) throw new Error('환경 변수 부족');
let OpenAI; for (const p of ['openai', path.join(process.cwd(), 'packages/pipeline/node_modules/openai'), path.join(process.cwd(), 'packages/app/node_modules/openai')]) { try { OpenAI = require(p); OpenAI = OpenAI.default ?? OpenAI; break; } catch {} }
if (!OpenAI) throw new Error('openai 패키지를 찾지 못했습니다');
if (!process.env.OPENAI_API_KEY && fs.existsSync('.env')) for (const line of fs.readFileSync('.env', 'utf8').split('\n')) { const m = line.match(/^\s*([A-Z0-9_]+)\s*=\s*"?([^"\n]*)"?\s*$/); if (m && !process.env[m[1]]) process.env[m[1]] = m[2]; }
const MODEL = 'gpt-6.2-sol', EFFORT = 'high', PRICE = [2, 10, 0.1];
const CAP = +(process.env.CAP || 3.0), STOP_AT = +(process.env.STOP_AT || 2.8), PANCAP = +(process.env.PANCAP || 1.0);
const cost = u => { const c = u?.input_tokens_details?.cached_tokens || 0; return ((u.input_tokens - c) * PRICE[0] + c * PRICE[2] + u.output_tokens * PRICE[1]) / 1e6; };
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
  if (pan + EST > PANCAP) return [5, `상한 도달: 판 누적 $${pan.toFixed(3)} + 예상 $${EST} > $${PANCAP}`];
  res[KEY] = { pan: PAN, est: EST }; fs.writeFileSync(RES, JSON.stringify(res)); return null; });
if (refuse) { console.log(refuse[1]); process.exit(refuse[0]); }
const release = () => locked(() => { const res = reserved(); delete res[KEY]; fs.writeFileSync(RES, JSON.stringify(res)); });
const t0 = Date.now(); console.log(`[${PAN}/${NAME}] 호출 중 (${MODEL}, ${EFFORT})`);
let res, dropped = null;
const client = new OpenAI({ maxRetries: 0, timeout: 60 * 60 * 1000 });
const call = opts => client.responses.stream({ model: MODEL, ...opts, input: [{ role: 'user', content: prompt }] }).finalResponse();
const fail = e => { release(); fs.writeFileSync(OUTFILE + '.error.txt', String(e.stack || e)); console.log('실패:', String(e.message).slice(0, 300)); process.exit(2); };
try { res = await call({ reasoning: { effort: EFFORT } }); }
catch (e) { if (e.status === 400 && /reasoning|effort|unsupported/i.test(String(e.message))) { dropped = String(e.message).slice(0, 160); try { res = await call({}); } catch (e2) { fail(e2); } } else fail(e); }
fs.writeFileSync(OUTFILE, res.output_text);
const c = cost(res.usage);
locked(() => { fs.appendFileSync(LEDGER, JSON.stringify({ time: new Date().toISOString(), pan: PAN, step: NAME, model: res.model, seconds: Math.round((Date.now() - t0) / 1000), optionDropped: dropped, input_tokens: res.usage.input_tokens, cached_tokens: res.usage.input_tokens_details?.cached_tokens || 0, output_tokens: res.usage.output_tokens, costUSD: c }) + '\n'); const r = reserved(); delete r[KEY]; fs.writeFileSync(RES, JSON.stringify(r)); });
console.log(`[${PAN}/${NAME}] 완료 ${Math.round((Date.now() - t0) / 1000)}초 $${c.toFixed(3)} (누적 $${sum(ledger()).toFixed(2)})`);
