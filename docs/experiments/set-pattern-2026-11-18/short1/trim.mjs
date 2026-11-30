// short1 (2026-12-01): loop1/fix.mjs 복사, 프롬프트·재료만 바꿈(고친 판 〈보기〉 줄이기). 원 주석 아래.
// loop1 (2026-12-01): fix1/fix.mjs 복사, 입력 경로만 바꿈(G5·G6, r1/aggregate-out.md). 프롬프트 글자 그대로. 원 주석: fix1 (2026-12-01): gen2/gen.mjs 복사, 프롬프트·재료만 바꿈(채점 이유+전형 문제 목록으로 한 번 고치기). 원 주석: gen2 (2026-11-30): gen1/gen.mjs 복사, 프롬프트·재료만 바꿈(BP=BP-gen.md, 주제 고정 G3/G4, 규칙 8). 원 주석: gen1 (2026-11-30): 설계도(BP.md)만 주고 공시 12번 쌍둥이 생성. deep-item-v5 run.mjs 의 OpenAI 호출 방식(responses.stream, reasoning effort high, gpt-6.2-sol은 developer 메시지) 을 따름. 재시도·수리 호출 없음.
// 사용(저장소 루트): STEP=f3|f4 node docs/experiments/set-pattern-2026-11-18/gen1/gen.mjs   (g?p=호출1 지문, g?q=호출2 문항)
import fs from 'node:fs'; import path from 'node:path'; import { fileURLToPath } from 'node:url'; import { createRequire } from 'node:module';
const DIR = path.dirname(fileURLToPath(import.meta.url)); const require = createRequire(path.join(process.cwd(), 'package.json'));
let OpenAI; for (const p of ['openai', path.join(process.cwd(), 'packages/pipeline/node_modules/openai'), path.join(process.cwd(), 'packages/app/node_modules/openai')]) { try { OpenAI = require(p); OpenAI = OpenAI.default ?? OpenAI; break; } catch {} }
if (!OpenAI) throw new Error('openai 패키지를 찾지 못했습니다');
if (!process.env.OPENAI_API_KEY && fs.existsSync('.env')) for (const line of fs.readFileSync('.env', 'utf8').split('\n')) { const m = line.match(/^\s*([A-Z0-9_]+)\s*=\s*"?([^"\n]*)"?\s*$/); if (m && !process.env[m[1]]) process.env[m[1]] = m[2]; }
const MODEL = 'gpt-6.2-sol', EFFORT = 'high';
const client = new OpenAI({ maxRetries: 0, timeout: 60 * 60 * 1000 });
const STEP = process.env.STEP; const n = STEP[1]; const D = path.join(DIR, 'S' + n); fs.mkdirSync(D, { recursive: true }); // STEP=t3..t6 (FIX<n>→SHORT<n>)
const LIMIT = { 3: 631, 4: 573, 5: 555, 6: 422 }[n]; // loop1/quality-5b.md 의 GEN 〈보기〉 글자 수
const FD = n <= 4 ? path.join(DIR, '..', 'fix1', 'F' + n) : path.join(DIR, '..', 'loop1', 'F' + n);
const q = fs.readFileSync(path.join(FD, 'fix-response.md'), 'utf8');
const P = q.match(/## 지문\s*\n([\s\S]*?)(?=\n## )/)[1].trim(), Q = q.match(/## 문항\s*\n([\s\S]*?)(?=\n## )/)[1].trim(), A = q.match(/## 정답\s*\n+([^\n]*)/)[1].trim(), C = q.match(/## 경쟁 선지\s*\n([\s\S]*?)(?=\n## )/)[1].trim();
const prompt = `너는 수능 국어 독서 영역 출제자다. [지문]과 [문항]은 완성된 〈보기〉 문항이다. 〈보기〉가 너무 길다. 〈보기〉를 공백 포함 ${LIMIT}자 이하로 줄여라.
지킬 것: (1) 정답 선지와 경쟁 선지를 판정하는 데 필요한 사실과 그 순서는 모두 남긴다. 특히 학생을 착각하게 만드는 미끼 사실과, 맞는 판정을 하려면 따라가야 하는 과정은 지우지 않는다. (2) 어느 선지 판정에도 쓰이지 않는 사실, 같은 내용을 되풀이한 문장, 꾸밈말을 먼저 뺀다. (3) 지문은 바꾸지 않는다. 선지는 그대로 두되, 뺀 사실을 선지가 쓰고 있으면 그 선지만 최소한으로 고친다. (4) 정답 번호와 각 선지의 맞음/틀림은 바뀌면 안 된다. (5) 〈보기〉 판정 낱말(지문의 범주 이름)을 새로 넣지 않는다.
출력 형식: '## 〈보기〉'(줄인 〈보기〉 전문), '## 선지'(①~⑤ 전문, 바꾼 선지는 끝에 (수정) 표시), '## 정답'(번호 하나), '## 글자 수'(줄인 〈보기〉 공백 포함 글자 수), '## 뺀 것'(뺀 문장·구절마다 한 줄).
[지문]
${P}
[문항]
${Q}

정답: ${A}

## 경쟁 선지
${C}`;
const tag = 'trim'; fs.writeFileSync(path.join(D, tag + '-prompt.md'), prompt);
const t0 = Date.now(); console.log(`[${STEP}] 호출 중 (${MODEL}, ${EFFORT})...`);
const res = await client.responses.stream({ model: MODEL, reasoning: { effort: EFFORT }, input: [{ role: 'developer', content: '' }, { role: 'user', content: prompt }].slice(1) }).finalResponse();
fs.writeFileSync(path.join(D, tag + '-response.md'), res.output_text);
const up = path.join(D, 'usage.json'); const log = fs.existsSync(up) ? JSON.parse(fs.readFileSync(up, 'utf8')) : [];
log.push({ stage: tag, model: res.model, seconds: Math.round((Date.now() - t0) / 1000), usage: res.usage }); fs.writeFileSync(up, JSON.stringify(log, null, 2));
console.log(`[${STEP}] 완료 ${Math.round((Date.now() - t0) / 1000)}초`, JSON.stringify(res.usage));
