// jt5b (2026-12-04): jt5/call.mjs 복사 후 판·단계를 rewrite 하나로 줄임. 생성 gpt-6.2-sol, effort high, maxRetries 0, 타임아웃 60분.
// 옵션을 모델이 받지 않으면 그 옵션만 빼고 한 번 다시 부르며 usage.json 의 optionDropped 에 적는다. 비용 상한 $0.5(누적이 STOP_AT 이상이면 호출 전에 멈춤).
// 사용(저장소 루트): node docs/experiments/set-pattern-2026-11-18/jt5b/call.mjs            (RETRY_DIFF 환경변수가 있으면 프롬프트 끝에 재시도 문구를 붙임)
import fs from 'node:fs'; import path from 'node:path'; import { fileURLToPath } from 'node:url'; import { createRequire } from 'node:module';
const DIR = path.dirname(fileURLToPath(import.meta.url)); const J5 = path.join(DIR, '..', 'jt5'); const TG = path.join(DIR, '..', '..', '..', 'handoffs', 'strategy', 'twin-gen');
const require = createRequire(path.join(process.cwd(), 'package.json'));
let OpenAI; for (const p of ['openai', path.join(process.cwd(), 'packages/pipeline/node_modules/openai'), path.join(process.cwd(), 'packages/app/node_modules/openai')]) { try { OpenAI = require(p); OpenAI = OpenAI.default ?? OpenAI; break; } catch {} }
if (!OpenAI) throw new Error('openai 패키지를 찾지 못했습니다');
if (!process.env.OPENAI_API_KEY && fs.existsSync('.env')) for (const line of fs.readFileSync('.env', 'utf8').split('\n')) { const m = line.match(/^\s*([A-Z0-9_]+)\s*=\s*"?([^"\n]*)"?\s*$/); if (m && !process.env[m[1]]) process.env[m[1]] = m[2]; }
const MODEL = 'gpt-6.2-sol', EFFORT = 'high', PRICE = { 'gpt-6.2-sol': [2, 10, 0.1] }; // $/1M: 입력, 출력, 캐시 입력
const CAP = 0.5, STOP_AT = Number(process.env.STOP_AT || 0.5);
const cost = (m, u) => { const p = PRICE[m] || [0, 0, 0]; const c = u?.input_tokens_details?.cached_tokens || 0; return ((u.input_tokens - c) * p[0] + c * p[2] + u.output_tokens * p[1]) / 1e6; };
const up = path.join(DIR, 'usage.json'); const log = fs.existsSync(up) ? JSON.parse(fs.readFileSync(up, 'utf8')) : [];
const cum = log.reduce((s, e) => s + (e.costUSD || 0), 0);
if (cum >= STOP_AT) { console.log(`누적 $${cum.toFixed(3)} >= $${STOP_AT}: 멈춤(상한 $${CAP})`); process.exit(3); }
const rd = f => fs.readFileSync(f, 'utf8').trim();
const E = rd(path.join(TG, 'jt5b', 'RULES-E-readability.md')), ORIG = rd(path.join(J5, 'ORIG.txt')), SRC = rd(path.join(J5, 'C2', 'chosen.md'));
const calcT = SRC.slice(SRC.lastIndexOf('## 계산표')).trim();
const head = rd(path.join(DIR, 'prompt-head.txt'));
const retry = process.env.RETRY_DIFF ? `\n지난 판은 [낱말 대응표]에 없는 선지·〈보기〉 변경이 있었다: ${process.env.RETRY_DIFF}. 이번엔 지키라.` : '';
const prompt = `${head}\n[표현 규칙] ${E} [원본 기출] ${ORIG} [현재 판] ${SRC} [계산표] ${calcT}${retry}`;
const tag = process.env.TAG || 'rewrite';
fs.writeFileSync(path.join(DIR, `${tag}-prompt.md`), prompt);
fs.appendFileSync(path.join(DIR, 'inputs.md'), `## ${tag} (${MODEL})\n- twin-gen/jt5b/RULES-E-readability.md (E 전문)\n- jt5/ORIG.txt (원본 기출)\n- jt5/C2/chosen.md (현재 판 SRC 전문)\n- jt5/C2/chosen.md 의 ## 계산표 (계산표)\n- prompt-head.txt (지시문 프롬프트)${retry ? '\n- 재시도 문구(지난 판 diff)' : ''}\n\n`);
const t0 = Date.now(); console.log(`[${tag}] 호출 중 (${MODEL}, ${EFFORT}) 누적 $${cum.toFixed(3)}`);
let dropped = null, res;
const client = new OpenAI({ maxRetries: 0, timeout: 60 * 60 * 1000 });
const call = opts => client.responses.stream({ model: MODEL, ...opts, input: [{ role: 'user', content: prompt }] }).finalResponse();
try { res = await call({ reasoning: { effort: EFFORT } }); }
catch (e) { if (e.status === 400 && /reasoning|effort|unsupported/i.test(String(e.message))) { dropped = `reasoning.effort (${String(e.message).slice(0, 160)})`; res = await call({}); } else { fs.writeFileSync(path.join(DIR, `${tag}-error.txt`), String(e.stack || e)); console.log('실패:', String(e.message).slice(0, 300)); process.exit(2); } }
fs.writeFileSync(path.join(DIR, `${tag}.md`), res.output_text);
const c = cost(MODEL, res.usage); log.push({ step: tag, model: res.model, seconds: Math.round((Date.now() - t0) / 1000), optionDropped: dropped, costUSD: c, usage: res.usage }); fs.writeFileSync(up, JSON.stringify(log, null, 2));
console.log(`[${tag}] 완료 ${Math.round((Date.now() - t0) / 1000)}초 $${c.toFixed(3)} (누적 $${(cum + c).toFixed(3)})`, JSON.stringify(res.usage));
if (!['## 지문', '## 문항', '## 낱말 대응표', '## 용어표', '## 문장표', '## 계산표'].every(h => res.output_text.includes(h))) { fs.writeFileSync(path.join(DIR, `${tag}-FORMAT-FAIL.txt`), '절 머리 없음'); console.log('형식 실패: 절 머리 없음'); process.exit(4); }
