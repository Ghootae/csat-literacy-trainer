// noja1 (2026-12-01): loop1/fix.mjs 복사, 프롬프트 세 곳(가·나·다)과 발문·입력 폴더만 노자용으로 바꿈. 원 주석: loop1 (2026-12-01): fix1/fix.mjs 복사, 입력 경로만 바꿈(G5·G6, r1/aggregate-out.md). 프롬프트 글자 그대로. 원 주석: fix1 (2026-12-01): gen2/gen.mjs 복사, 프롬프트·재료만 바꿈(채점 이유+전형 문제 목록으로 한 번 고치기). 원 주석: gen2 (2026-11-30): gen1/gen.mjs 복사, 프롬프트·재료만 바꿈(BP=BP-gen.md, 주제 고정 G3/G4, 규칙 8). 원 주석: gen1 (2026-11-30): 설계도(BP.md)만 주고 공시 12번 쌍둥이 생성. deep-item-v5 run.mjs 의 OpenAI 호출 방식(responses.stream, reasoning effort high, gpt-6.2-sol은 developer 메시지) 을 따름. 재시도·수리 호출 없음.
// 사용(저장소 루트): STEP=f3|f4 node docs/experiments/set-pattern-2026-11-18/gen1/gen.mjs   (g?p=호출1 지문, g?q=호출2 문항)
import fs from 'node:fs'; import path from 'node:path'; import { fileURLToPath } from 'node:url'; import { createRequire } from 'node:module';
const DIR = path.dirname(fileURLToPath(import.meta.url)); const require = createRequire(path.join(process.cwd(), 'package.json'));
let OpenAI; for (const p of ['openai', path.join(process.cwd(), 'packages/pipeline/node_modules/openai'), path.join(process.cwd(), 'packages/app/node_modules/openai')]) { try { OpenAI = require(p); OpenAI = OpenAI.default ?? OpenAI; break; } catch {} }
if (!OpenAI) throw new Error('openai 패키지를 찾지 못했습니다');
if (!process.env.OPENAI_API_KEY && fs.existsSync('.env')) for (const line of fs.readFileSync('.env', 'utf8').split('\n')) { const m = line.match(/^\s*([A-Z0-9_]+)\s*=\s*"?([^"\n]*)"?\s*$/); if (m && !process.env[m[1]]) process.env[m[1]] = m[2]; }
const MODEL = 'gpt-6.2-sol', EFFORT = 'high';
const client = new OpenAI({ maxRetries: 0, timeout: 60 * 60 * 1000 });
const ORIG = fs.readFileSync(path.join(DIR, 'ORIG.md'), 'utf8').trim(), BP = fs.readFileSync(path.join(DIR, 'BP.md'), 'utf8').trim(), CHK = fs.readFileSync(path.join(DIR, 'CHECKLIST.md'), 'utf8').trim();
const STEP = process.env.STEP; const n = STEP[1]; const D = path.join(DIR, 'F' + n); fs.mkdirSync(D, { recursive: true }); // STEP=f7|f8 (GEN7→FIX7, GEN8→FIX8)
const GD = path.join(DIR, 'G' + n);
const r1 = fs.readFileSync(path.join(GD, 'call1-response.md'), 'utf8'), r2 = fs.readFileSync(path.join(GD, 'call2-response.md'), 'utf8');
const P = r1.match(/## 지문\s*\n([\s\S]*?)(?=\n## |$)/)[1].trim();
const Q = r2.match(/## 문항\s*\n([\s\S]*?)(?=\n## )/)[1].trim(), A = r2.match(/## 정답\s*\n+([^\n]*)/)[1].trim(), C = r2.match(/## 경쟁 선지\s*\n([\s\S]*?)(?=\n## )/)[1].trim();
const agg = fs.readFileSync(path.join(DIR, 'r1', 'aggregate-out.md'), 'utf8'); const folder = { 7: 'N02 GEN7', 8: 'N03 GEN8' }[n];
const sec = agg.split('### ' + folder)[1].split('\n### ')[0]; const REASONS = sec.split('\n').filter(l => l.startsWith('- r')).join('\n'); if (REASONS.split('\n').length !== 8) throw new Error('평가 이유 8줄 아님');
const S = Q.match(/대한 (.+?)의 평가/)[1];
const prompt = `너는 수능 국어 독서 영역 출제자다. [지문]과 [문항]은 [원본 문항]의 쌍둥이로 만든 것이다. 평가자 8명이 이 문항을 [평가 이유]처럼 평가했다. [전형 문제 목록]을 보고 먼저 이 문항이 T1~T6 중 어디에 해당하는지 평가 이유를 근거로 진단한 뒤, 해당하는 곳만 고쳐라. 주제와 정답의 짜임(겹치는 한 점 때문에 목적까지 같다고 보는 착각)은 유지한다. 해당하지 않는 곳은 바꾸지 않는다. 고친 뒤에도 정답은 지문만으로 하나로 정해져야 하고, 내용은 실제 인물의 실제 견해대로여야 한다. 설계도의 D·E·F절도 계속 지킨다. [전형 문제 목록]의 '규정'은 이 문항에서 '해석자의 입장'으로, '범주'는 '목적'으로 읽는다.
출력 형식: '## 진단'(T1~T6 각각 해당/해당 아님과 근거 한 줄), '## 지문'(고친 지문 전문, 문단 사이 빈 줄), '## 문항'(발문 '〈보기〉를 참고할 때, 윗글의 사상가들에 대한 ${S}의 평가로 적절하지 않은 것은?', 〈보기〉, ①~⑤), '## 정답'(번호 하나), '## 경쟁 선지'(번호와, 학생이 왜 틀렸다고 착각하는지·맞다고 판정하려면 〈보기〉의 어떤 과정을 따라가야 하는지 두 줄), '## 바꾼 곳'(지문·〈보기〉·선지에서 바꾼 문장마다 전/후 한 줄씩).
[원본 문항]
${ORIG}
[설계도]
${BP}
[전형 문제 목록]
${CHK}
[지문]
${P}
[문항]
${Q}

정답: ${A}

## 경쟁 선지
${C}
[평가 이유]
${REASONS}`;
const tag = 'fix'; fs.writeFileSync(path.join(D, tag + '-prompt.md'), prompt);
const t0 = Date.now(); console.log(`[${STEP}] 호출 중 (${MODEL}, ${EFFORT})...`);
const res = await client.responses.stream({ model: MODEL, reasoning: { effort: EFFORT }, input: [{ role: 'developer', content: '' }, { role: 'user', content: prompt }].slice(1) }).finalResponse();
fs.writeFileSync(path.join(D, tag + '-response.md'), res.output_text);
const up = path.join(D, 'usage.json'); const log = fs.existsSync(up) ? JSON.parse(fs.readFileSync(up, 'utf8')) : [];
log.push({ stage: tag, model: res.model, seconds: Math.round((Date.now() - t0) / 1000), usage: res.usage }); fs.writeFileSync(up, JSON.stringify(log, null, 2));
console.log(`[${STEP}] 완료 ${Math.round((Date.now() - t0) / 1000)}초`, JSON.stringify(res.usage));
