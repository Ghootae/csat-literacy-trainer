// loop1 (2026-12-01): gen2/gen.mjs 복사, 호출 1 프롬프트의 주제 문장만 새 주제 고르기로 교체. 원 주석: gen2 (2026-11-30): gen1/gen.mjs 복사, 프롬프트·재료만 바꿈(BP=BP-gen.md, 주제 고정 G3/G4, 규칙 8). 원 주석: gen1 (2026-11-30): 설계도(BP.md)만 주고 공시 12번 쌍둥이 생성. deep-item-v5 run.mjs 의 OpenAI 호출 방식(responses.stream, reasoning effort high, gpt-6.2-sol은 developer 메시지) 을 따름. 재시도·수리 호출 없음.
// 사용(저장소 루트): STEP=g5p|g5q|g6p|g6q node docs/experiments/set-pattern-2026-11-18/gen1/gen.mjs   (g?p=호출1 지문, g?q=호출2 문항)
import fs from 'node:fs'; import path from 'node:path'; import { fileURLToPath } from 'node:url'; import { createRequire } from 'node:module';
const DIR = path.dirname(fileURLToPath(import.meta.url)); const require = createRequire(path.join(process.cwd(), 'package.json'));
let OpenAI; for (const p of ['openai', path.join(process.cwd(), 'packages/pipeline/node_modules/openai'), path.join(process.cwd(), 'packages/app/node_modules/openai')]) { try { OpenAI = require(p); OpenAI = OpenAI.default ?? OpenAI; break; } catch {} }
if (!OpenAI) throw new Error('openai 패키지를 찾지 못했습니다');
if (!process.env.OPENAI_API_KEY && fs.existsSync('.env')) for (const line of fs.readFileSync('.env', 'utf8').split('\n')) { const m = line.match(/^\s*([A-Z0-9_]+)\s*=\s*"?([^"\n]*)"?\s*$/); if (m && !process.env[m[1]]) process.env[m[1]] = m[2]; }
const MODEL = 'gpt-6.2-sol', EFFORT = 'high';
const client = new OpenAI({ maxRetries: 0, timeout: 60 * 60 * 1000 });
const ORIG = fs.readFileSync(path.join(DIR, 'ORIG.md'), 'utf8').trim(), BP = fs.readFileSync(path.join(DIR, 'BP.md'), 'utf8').trim();
const STEP = process.env.STEP; const n = STEP[1]; const kind = STEP[2]; const D = path.join(DIR, 'G' + n); fs.mkdirSync(D, { recursive: true });
let prompt;
const TOPICS = { 3: '유럽연합 일반개인정보보호규정의 처리 위탁(관리자·수탁자·재수탁자)', 4: '방문판매 등에 관한 법률의 다단계판매와 후원방문판매' };
if (kind === 'p') {
  let EXCLUDE = '';
  if (n === '6') { const r = fs.readFileSync(path.join(DIR, 'G5', 'call1-response.md'), 'utf8'); const m = r.match(/## 고른 주제와 이유\s*\n+([\s\S]*?)(?=\n## )/); if (!m) throw new Error('G5 고른 주제 절 없음'); EXCLUDE = ', ' + (process.env.G5_TOPIC || m[1].trim().split('\n')[0].replace(/^[*\-\s]+/, '')); }
  fs.writeFileSync(path.join(D, 'EXCLUDE.txt'), EXCLUDE);
  prompt = `너는 수능 국어 독서 영역 출제자다. [원본 문항]은 수능 기출이고, [설계도]는 이 문항의 정답 선지가 어떻게 만들어졌는지와 주제가 다른 쌍둥이를 만들 때 지킬 것(F절)을 적은 것이다. 쌍둥이 문항을 위한 지문을 써라.
먼저 설계도 F절 1~3을 만족하는 실제 제도·법·개념 주제 후보 3개를 표로 비교하고 하나를 고른다. 다음 주제는 쓰지 않는다: 청탁금지법, 자본시장법(공시·내부자 거래), 유럽연합 일반개인정보보호규정의 처리 위탁, 방문판매법의 다단계판매·후원방문판매${EXCLUDE}. 고른 주제로 지문 다섯 문단, 1,500~1,800자(공백 포함)를 쓴다. 설계도 D절 '갖출 것'은 모두 넣고 '말하면 안 될 것'은 넣지 않는다. 특히 F절 2번과 8번을 위해, 경쟁 선지가 될 예외 문장은 〈보기〉의 과정(시점 순서, 미리 세운 계획, 산정 근거, 누가 언제 무엇을 알았는지 등)을 따라가야 적용할 수 있는 형태로 쓴다. 내용은 실제 제도대로 쓰고, 확실하지 않은 숫자는 넣지 않는다.
출력 형식: '## 주제 후보', '## 고른 주제와 이유', '## 지문'(문단 사이 빈 줄 하나, 문단 번호 표시 없음), '## 설계도 대응'(D절 항목마다 지문 어디인지 한 줄, 경쟁 선지용 예외 문장이 어느 것인지 한 줄).
[원본 문항]
${ORIG}
[설계도]
${BP}`;
} else {
  const r = fs.readFileSync(path.join(DIR, 'G' + n, 'call1-response.md'), 'utf8'); const m = r.match(/## 지문\s*\n([\s\S]*?)(?=\n## |$)/); if (!m) throw new Error('지문 절 없음'); const P = m[1].trim();
  prompt = `너는 수능 국어 독서 영역 출제자다. [지문]으로 [원본 문항]과 같은 짜임의 〈보기〉 문항 하나를 써라. 발문은 '윗글을 바탕으로 〈보기〉를 이해한 내용으로 적절하지 않은 것은?'. 설계도 C절의 다섯 선지 역할, E절의 〈보기〉 조건, F절 4~8을 지킨다. 특히 F절 8번: 경쟁 선지(맞는 선지인데 틀려 보이는 것)는 〈보기〉의 과정을 끝까지 따라가야 맞다는 것이 드러나야 하고, 〈보기〉가 그 판정을 한 문장으로 알려 주면 안 된다. 정답은 지문만으로 하나로 정해져야 한다.
출력 형식: '## 문항'(발문, 〈보기〉, ①~⑤), '## 정답'(번호 하나), '## 경쟁 선지'(번호 하나와, 학생이 왜 틀렸다고 착각하는지·맞다고 판정하려면 〈보기〉의 어떤 과정을 따라가야 하는지 두 줄), '## 선지별 근거'(표: 선지, 맞음/틀림, 판정 과정, 근거 문단), '## 스스로 점검'(F절 1~8 각각 지켰는지 한 줄씩).
[원본 문항]
${ORIG}
[설계도]
${BP}
[지문]
${P}`;
}
const tag = kind === 'p' ? 'call1' : 'call2'; fs.writeFileSync(path.join(D, tag + '-prompt.md'), prompt);
const t0 = Date.now(); console.log(`[${STEP}] 호출 중 (${MODEL}, ${EFFORT})...`);
const res = await client.responses.stream({ model: MODEL, reasoning: { effort: EFFORT }, input: [{ role: 'developer', content: '' }, { role: 'user', content: prompt }].slice(1) }).finalResponse();
fs.writeFileSync(path.join(D, tag + '-response.md'), res.output_text);
const up = path.join(D, 'usage.json'); const log = fs.existsSync(up) ? JSON.parse(fs.readFileSync(up, 'utf8')) : [];
log.push({ stage: tag, model: res.model, seconds: Math.round((Date.now() - t0) / 1000), usage: res.usage }); fs.writeFileSync(up, JSON.stringify(log, null, 2));
console.log(`[${STEP}] 완료 ${Math.round((Date.now() - t0) / 1000)}초`, JSON.stringify(res.usage));
