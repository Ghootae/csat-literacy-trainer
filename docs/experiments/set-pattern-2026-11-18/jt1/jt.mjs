// jt1 (2026-12-02): gen2/gen.mjs · noja1/gen.mjs · loop1/fix.mjs · noja1/fix.mjs · short1/trim.mjs 의 호출 방식(모델 gpt-6.2-sol, reasoning high, responses.stream, 재시도 없음)과 프롬프트를 한 파일로 모음.
// 사용(저장소 루트): STEP=<단계> node docs/experiments/set-pattern-2026-11-18/jt1/jt.mjs
//  tg|tn = 주제 고르기(공시|노자) / cg<1|2><p|q> = 지금 절차 공시 생성 호출1|2 / cg<3|4><p|q> = 지금 절차 노자 생성 /
//  ng<1..4> = 새 규칙 함께 생성 / cf<1..4> = 지금 절차 고치기 / ct<1..4> = 줄이기 / nf<1..4> = 새 규칙 고치기
import fs from 'node:fs'; import path from 'node:path'; import { fileURLToPath } from 'node:url'; import { createRequire } from 'node:module';
const DIR = path.dirname(fileURLToPath(import.meta.url)); const require = createRequire(path.join(process.cwd(), 'package.json'));
let OpenAI; for (const p of ['openai', path.join(process.cwd(), 'packages/pipeline/node_modules/openai'), path.join(process.cwd(), 'packages/app/node_modules/openai')]) { try { OpenAI = require(p); OpenAI = OpenAI.default ?? OpenAI; break; } catch {} }
if (!OpenAI) throw new Error('openai 패키지를 찾지 못했습니다');
if (!process.env.OPENAI_API_KEY && fs.existsSync('.env')) for (const line of fs.readFileSync('.env', 'utf8').split('\n')) { const m = line.match(/^\s*([A-Z0-9_]+)\s*=\s*"?([^"\n]*)"?\s*$/); if (m && !process.env[m[1]]) process.env[m[1]] = m[2]; }
const MODEL = 'gpt-6.2-sol', EFFORT = 'high';
const SP = path.join(DIR, '..'), TG = path.join(DIR, '../../../handoffs/strategy/twin-gen'), TW = path.join(DIR, '../../../handoffs/strategy/twin-gongsi12'), TN = path.join(DIR, '../../../handoffs/strategy/twin-noja16');
const rd = (p) => fs.readFileSync(p, 'utf8');
const RULES = (() => { const t = rd(path.join(TG, 'RULES-joint-twin-v1.md')); const a = t.indexOf('## 2. 일반 규칙'); const b = t.indexOf('\n## 3.'); return t.slice(a, b).trim(); })();
const ORIG_G = rd(path.join(SP, 'loop1/ORIG.md')).trim(), ORIG_N = rd(path.join(SP, 'noja1/ORIG.md')).trim();
const BP_G = rd(path.join(TW, 'BP-gen.md')).trim(), BP_N = rd(path.join(TN, 'BP-gen.md')).trim(), CHK = rd(path.join(TW, 'FIX-CHECKLIST.md')).trim();
const CAP = { g: { CAP_CHARS: 378, CAP_SENT: 7, CAP_ACTORS: 4 }, n: { CAP_CHARS: 352, CAP_SENT: 5, CAP_ACTORS: 1 } };
const client = new OpenAI({ maxRetries: 0, timeout: 60 * 60 * 1000 });
const sec = (t, h, end = true) => { const m = t.match(new RegExp('## ' + h + '\\s*\\n([\\s\\S]*?)(?=\\n## |$)')); return m ? m[1].trim() : null; };
async function call(prompt, D, tag) {
  fs.mkdirSync(D, { recursive: true }); fs.writeFileSync(path.join(D, tag + '-prompt.md'), prompt);
  const t0 = Date.now(); console.log(`[${process.env.STEP}] 호출 중 (${MODEL}, ${EFFORT})...`);
  const res = await client.responses.stream({ model: MODEL, reasoning: { effort: EFFORT }, input: [{ role: 'user', content: prompt }] }).finalResponse();
  fs.writeFileSync(path.join(D, tag + '-response.md'), res.output_text);
  const up = path.join(D, 'usage.json'); const log = fs.existsSync(up) ? JSON.parse(fs.readFileSync(up, 'utf8')) : [];
  log.push({ stage: tag, model: res.model, seconds: Math.round((Date.now() - t0) / 1000), usage: res.usage }); fs.writeFileSync(up, JSON.stringify(log, null, 2));
  console.log(`[${process.env.STEP}] 완료 ${Math.round((Date.now() - t0) / 1000)}초`, JSON.stringify(res.usage)); return res.output_text;
}
const topics = () => JSON.parse(rd(path.join(DIR, 'topics/chosen.json'))); // {1:{topic}, 2:{topic}, 3:{topic,P,Q,R,S}, 4:{...}}
const STEP = process.env.STEP; const kind = STEP.replace(/\d.*$/, ''); const n = STEP.match(/\d/)?.[0];
const isN = n >= 3; const CAPS = isN ? CAP.n : CAP.g;
const NEWGEN_STEM_G = '윗글을 바탕으로 〈보기〉를 이해한 내용으로 적절하지 않은 것은?';
const HUM = '이 문항은 인문 입장 짝이다. 규칙의 \'사건\'은 〈보기〉 인물의 주장 하나, \'사실\'은 그 주장 속 판단 하나, \'인물 행동의 이유\'는 그 주장이 그 인물의 실제 사상에서 나오는 근거로 읽는다. 실제 인물의 실제 견해로 쓴다.';
const CHECKJSON = '{"bogiFacts":[{"id":1,"span":"〈보기〉 안 구절 그대로","fact":"","role":"정오 근거|인물 알아보기|가리키기|행동 이유|시점 잇기"}], "factUse":[{"fact":1,"options":[{"no":2,"judgment":""}]}], "keyEvidence":[{"fact":0,"why":""}], "otherRoutes":"근거를 하나씩 지웠을 때 정답을 반박할 다른 길이 있는지", "actorReasons":[{"actor":"","action":"","reason":"","span":"이유가 드러나는 〈보기〉 구절"}], "realClaims":[{"sentence":"지문 문장 그대로","source":"조문·문헌","scope":"관할·시행 기준 또는 판본·인용 범위"}], "actors":[""]}';
const pqrs = (t) => `(P = ${t.P}, Q = ${t.Q}, R = ${t.R}, S = ${t.S})`;
if (kind === 'tg') {
  const prompt = `너는 수능 국어 독서 영역 출제자다. [원본 문항]과 같은 짜임의 쌍둥이 문항을 만들 실제 제도·법 주제를 고른다. [설계도] F절 1~3과 [규칙] R7을 만족하는 후보 5개를 표로 비교하고 서로 다른 둘을 고른다. 표의 열: 주제, 짝 두 규정(행동은 같고 한 관계만 다름), 예외 문장 후보, 1단 선지 재료(같은 제도 흐름 안), 핵심 단서 하나로 정답을 가를 수 있는 이유, 실제 법 범위에서 조심할 점. 다음 주제는 쓰지 않는다: 청탁금지법, 자본시장법(공시·내부자 거래), 유럽연합 일반개인정보보호규정의 처리 위탁, 방문판매법의 다단계판매·후원방문판매, 건설산업기본법 하도급, 민법 임대차·전대차.
출력 형식: '## 후보 표', '## 고른 주제'(두 줄, 줄마다 '주제 이름 | 짝 두 규정 | 예외 문장')
[원본 문항]
${ORIG_G}
[설계도]
${BP_G}
[규칙]
${RULES}`;
  await call(prompt, path.join(DIR, 'topics'), 'gongsi');
} else if (kind === 'tn') {
  const prompt = `너는 수능 국어 독서 영역(인문) 출제자다. [원본 문항]과 같은 짜임의 쌍둥이 문항을 만들 실제 고전·사상과 그 해석사 주제를 고른다. [설계도] F절 1~3·9~10과 [규칙] R7을 만족하는 후보 5개를 표로 비교하고 서로 다른 둘을 고른다. 표의 열: 주제, P·Q·R·S, P와 S가 같은 진영·학파인가(9), 정답의 틀린 라벨이 P에게도 반쯤 맞게 들리는 이유와 실제로 갈리는 방향(10), 확실하지 않은 사실 위험. 9·10 중 하나라도 못 갖춘 후보는 고르지 않는다. 『노자』 해석사, 복음서 기적·부활 해석사, 마르크스 『자본』 해석사는 쓰지 않는다.
출력 형식: '## 후보 표', '## 고른 주제'(두 줄, 줄마다 '주제 이름 | P | Q | R | S')
[원본 문항]
${ORIG_N}
[설계도]
${BP_N}
[규칙]
${RULES}`;
  await call(prompt, path.join(DIR, 'topics'), 'noja');
} else if (kind === 'cg') { // 지금 절차 생성
  const T = topics()[n]; const D = path.join(DIR, 'C' + n, 'gen'); const p1 = path.join(D, 'call1-response.md');
  if (STEP.endsWith('p')) {
    let prompt;
    if (!isN) prompt = `너는 수능 국어 독서 영역 출제자다. [원본 문항]은 수능 기출이고, [설계도]는 이 문항의 정답 선지가 어떻게 만들어졌는지와 주제가 다른 쌍둥이를 만들 때 지킬 것(F절)을 적은 것이다. 쌍둥이 문항을 위한 지문을 써라.
주제는 '${T.topic}'로 정해져 있다. 이 주제로 지문 다섯 문단, 1,500~1,800자(공백 포함)를 쓴다. 설계도 D절 '갖출 것'은 모두 넣고 '말하면 안 될 것'은 넣지 않는다. 특히 F절 2번과 8번을 위해, 경쟁 선지가 될 예외 문장은 〈보기〉의 과정(시점 순서, 미리 세운 계획, 산정 근거, 누가 언제 무엇을 알았는지 등)을 따라가야 적용할 수 있는 형태로 쓴다. 내용은 실제 제도대로 쓰고, 확실하지 않은 숫자는 넣지 않는다.
출력 형식: '## 지문'(문단 사이 빈 줄 하나, 문단 번호 표시 없음), '## 설계도 대응'(D절 항목마다 지문 어디인지 한 줄, 경쟁 선지용 예외 문장이 어느 것인지 한 줄).
[원본 문항]
${ORIG_G}
[설계도]
${BP_G}`;
    else prompt = `너는 수능 국어 독서 영역(인문) 출제자다. [원본 문항]은 수능 기출이고, [설계도]는 이 문항의 정답 선지가 어떻게 만들어졌는지와 주제가 다른 쌍둥이를 만들 때 지킬 것(F절)을 적은 것이다. 쌍둥이 문항을 위한 지문을 써라.
주제는 '${T.topic}'(P = ${T.P}, Q = ${T.Q}, R = ${T.R}, S = ${T.S})로 정해져 있다. 이 주제로 지문 한 편(가·나로 나누지 않음), 다섯~여섯 문단, 1,700~2,200자(공백 포함)를 쓴다. 설계도 D절 '갖출 것'은 모두 넣고 '말하면 안 될 것'은 넣지 않는다. P의 목적은 P 문단의 한 문장에 몰지 말고 두 문장 이상에 나누어 둔다. 실제 인물과 실제 견해로 쓰고, 확실하지 않은 세부(연도, 책 이름, 인용)는 넣지 않는다. 지문에 S는 나오지 않는다.
출력 형식: '## 고른 주제와 이유'(P·Q·R·S가 누구인지 한 줄씩, 9·10을 어떻게 갖췄는지 두 줄), '## 지문'(문단 사이 빈 줄 하나, 문단 번호 표시 없음), '## 설계도 대응'(D절 항목마다 지문 어디인지 한 줄).
[원본 문항]
${ORIG_N}
[설계도]
${BP_N}`;
    await call(prompt, D, 'call1');
  } else {
    const r = rd(p1); const P = sec(r, '지문'); if (!P) throw new Error('지문 절 없음');
    let prompt;
    if (!isN) prompt = `너는 수능 국어 독서 영역 출제자다. [지문]으로 [원본 문항]과 같은 짜임의 〈보기〉 문항 하나를 써라. 발문은 '윗글을 바탕으로 〈보기〉를 이해한 내용으로 적절하지 않은 것은?'. 설계도 C절의 다섯 선지 역할, E절의 〈보기〉 조건, F절 4~8을 지킨다. 특히 F절 8번: 경쟁 선지(맞는 선지인데 틀려 보이는 것)는 〈보기〉의 과정을 끝까지 따라가야 맞다는 것이 드러나야 하고, 〈보기〉가 그 판정을 한 문장으로 알려 주면 안 된다. 정답은 지문만으로 하나로 정해져야 한다.
출력 형식: '## 문항'(발문, 〈보기〉, ①~⑤), '## 정답'(번호 하나), '## 경쟁 선지'(번호 하나와, 학생이 왜 틀렸다고 착각하는지·맞다고 판정하려면 〈보기〉의 어떤 과정을 따라가야 하는지 두 줄), '## 선지별 근거'(표: 선지, 맞음/틀림, 판정 과정, 근거 문단), '## 스스로 점검'(F절 1~8 각각 지켰는지 한 줄씩).
[원본 문항]
${ORIG_G}
[설계도]
${BP_G}
[지문]
${P}`;
    else prompt = `너는 수능 국어 독서 영역(인문) 출제자다. [지문]으로 [원본 문항]과 같은 짜임의 〈보기〉 문항 하나를 써라. 발문은 '〈보기〉를 참고할 때, 윗글의 사상가들에 대한 {S}의 평가로 적절하지 않은 것은?'({S}는 〈보기〉 인물 이름). 설계도 C절의 다섯 선지 역할, E절의 〈보기〉 조건, F절 4~10을 지킨다. 〈보기〉 인물(S)은 [지문 설계]에 적힌 S 그대로 쓴다. 특히 F절 10번: 정답 선지의 틀린 라벨은 지문 P 문단의 내용과 반쯤 겹치는 말(같은 사상 쪽으로 끌어당긴다는 점)로 쓰고, 방향이 반대라는 것은 P 문단의 두 문장 이상을 모아야 드러나게 한다. 특히 F절 8번: 경쟁 선지는 겉 표지(같은 사상·학파)로는 틀려 보이고, 〈보기〉의 기준 문장을 지문 해석자의 해석 방식에 대 봐야 맞다는 것이 드러나야 한다. 정답은 지문과 〈보기〉만으로 하나로 정해져야 한다. 정답 번호는 ⑤로 고정하지 않아도 된다.
출력 형식: '## 문항'(발문, 〈보기〉, ①~⑤), '## 정답'(번호 하나), '## 경쟁 선지'(번호와, 학생이 왜 틀렸다고 착각하는지·맞다고 판정하려면 무엇을 대 봐야 하는지 두 줄), '## 선지별 근거'(표: 선지, 맞음/틀림, 판정 과정, 근거 문단), '## 스스로 점검'(F절 1~8 각각 한 줄).
[원본 문항]
${ORIG_N}
[설계도]
${BP_N}
[지문 설계]
${sec(r, '고른 주제와 이유')}
[지문]
${P}`;
    await call(prompt, D, 'call2');
  }
} else if (kind === 'ng') { // 새 규칙 함께 생성
  const T = topics()[n]; const D = path.join(DIR, 'N' + n, 'gen');
  const PARA = isN ? '다섯~여섯 문단, 1,700~2,200자(공백 포함), 지문에 S는 나오지 않고 P의 목적은 P 문단 두 문장 이상에 나누어' : '다섯 문단, 1,400~1,800자(공백 포함)';
  const STEM = isN ? `'〈보기〉를 참고할 때, 윗글의 사상가들에 대한 ${T.S}의 평가로 적절하지 않은 것은?'` : `'${NEWGEN_STEM_G}'`;
  const prompt = `너는 수능 국어 독서 영역 출제자다. [원본 문항]은 수능 기출이고, [설계도]는 이 문항의 정답 선지가 어떻게 만들어졌는지와 주제가 다른 쌍둥이를 만들 때 지킬 것이다. [규칙]은 쌍둥이를 만들 때 늘 지키는 일반 규칙이다. 주제는 '${T.topic}'${isN ? pqrs(T) : ''}로 정해져 있다. 이 주제로 지문과 〈보기〉 문항 하나를 함께 만든다.
순서를 지킨다. (1) 〈보기〉의 사건 하나와 그 안의 사실 목록, 사실마다 쓰는 선지와 그 선지에서의 판단을 표로 먼저 짠다. 정답 선지를 반박하는 데 필요한 근거(하나 또는 작은 묶음)를 정하고, 그 근거를 하나씩 지웠을 때 지문·〈보기〉·다른 선지로 정답 선지를 반박할 다른 길이 남지 않는지, 한 선지의 판정이 다른 선지의 정오를 저절로 정하지 않는지 확인한다. (2) 그 표에 맞는 지문을 쓴다. 지문은 제도·논지의 흐름 하나로, ${PARA}, 실제 범위대로 쓴다. 설계도 D절 '갖출 것'은 모두 넣고 '말하면 안 될 것'은 넣지 않는다. (3) 〈보기〉와 선지 다섯을 쓴다. 발문은 ${STEM}. 설계도 C절의 다섯 선지 역할과 E절의 〈보기〉 조건을 지킨다.
〈보기〉 크기 기준(원본에 대어 본 경고선): 공백 포함 ${CAPS.CAP_CHARS}자, 바깥 문장 ${CAPS.CAP_SENT}개, 이름 붙은 인물 ${CAPS.CAP_ACTORS}명을 넘지 않게 쓴다.
${isN ? HUM : ''}
정답은 지문과 〈보기〉만으로 하나로 정해져야 한다. 확실하지 않은 숫자·연도·인용은 넣지 않는다.
출력 형식: '## 사실-선지 표', '## 지문'(문단 사이 빈 줄 하나, 문단 번호 표시 없음), '## 문항'(발문, 〈보기〉, ①~⑤), '## 정답'(번호 하나), '## 경쟁 선지'(번호와 두 줄), '## 점검'(아래 꼴의 JSON 하나를 json 코드 블록으로)
${CHECKJSON}
[원본 문항] ${isN ? ORIG_N : ORIG_G} [설계도] ${isN ? BP_N : BP_G} [규칙] ${RULES}`;
  await call(prompt, D, 'gen');
} else if (kind === 'cf') { // 지금 절차 고치기 (공시=loop1/fix.mjs, 노자=noja1/fix.mjs+noja2 (가)(나)(다))
  const D = path.join(DIR, 'C' + n, 'fix'); const GD = path.join(DIR, 'C' + n, 'gen');
  const r1 = rd(path.join(GD, 'call1-response.md')), r2 = rd(path.join(GD, 'call2-response.md'));
  const P = sec(r1, '지문'); const Q = r2.match(/## 문항\s*\n([\s\S]*?)(?=\n## )/)[1].trim(), A = r2.match(/## 정답\s*\n+([^\n]*)/)[1].trim(), C = r2.match(/## 경쟁 선지\s*\n([\s\S]*?)(?=\n## )/)[1].trim();
  const agg = rd(path.join(DIR, 'r1', 'aggregate-out.md')); const folder = JSON.parse(rd(path.join(DIR, 'r1', 'KEY.json'))).find(k => k.key === 'CGEN' + n).folder;
  const s = agg.split('### ' + folder + ' ')[1].split('\n### ')[0]; const REASONS = s.split('\n').filter(l => l.startsWith('- r')).join('\n'); if (REASONS.split('\n').length !== 8) throw new Error('평가 이유 8줄 아님');
  let head;
  if (!isN) head = `너는 수능 국어 독서 영역 출제자다. [지문]과 [문항]은 [원본 문항]의 쌍둥이로 만든 것이다. 평가자 8명이 이 문항을 [평가 이유]처럼 평가했다. [전형 문제 목록]을 보고 먼저 이 문항이 T1~T6 중 어디에 해당하는지 평가 이유를 근거로 진단한 뒤, 해당하는 곳만 고쳐라. 주제와 정답의 짜임(대상을 한 칸 잘못 배정하는 착각)은 유지한다. 해당하지 않는 곳은 바꾸지 않는다. 고친 뒤에도 정답은 지문만으로 하나로 정해져야 하고, 내용은 실제 제도대로여야 한다. 설계도의 D·E·F절도 계속 지킨다.
출력 형식: '## 진단'(T1~T6 각각 해당/해당 아님과 근거 한 줄), '## 지문'(고친 지문 전문, 문단 사이 빈 줄), '## 문항'(발문 '윗글을 바탕으로 〈보기〉를 이해한 내용으로 적절하지 않은 것은?', 〈보기〉, ①~⑤), '## 정답'(번호 하나), '## 경쟁 선지'(번호와, 학생이 왜 틀렸다고 착각하는지·맞다고 판정하려면 〈보기〉의 어떤 과정을 따라가야 하는지 두 줄), '## 바꾼 곳'(지문·〈보기〉·선지에서 바꾼 문장마다 전/후 한 줄씩).`;
  else { const S = Q.match(/대한 (.+?)의 평가/)[1]; head = `너는 수능 국어 독서 영역 출제자다. [지문]과 [문항]은 [원본 문항]의 쌍둥이로 만든 것이다. 평가자 8명이 이 문항을 [평가 이유]처럼 평가했다. [전형 문제 목록]을 보고 먼저 이 문항이 T1~T6 중 어디에 해당하는지 평가 이유를 근거로 진단한 뒤, 해당하는 곳만 고쳐라. 주제와 정답의 짜임(겹치는 한 점 때문에 목적까지 같다고 보는 착각)은 유지한다. 해당하지 않는 곳은 바꾸지 않는다. 고친 뒤에도 정답은 지문만으로 하나로 정해져야 하고, 내용은 실제 인물의 실제 견해대로여야 한다. 설계도의 D·E·F절도 계속 지킨다. [전형 문제 목록]의 '규정'은 이 문항에서 '해석자의 입장'으로, '범주'는 '목적'으로 읽는다.
출력 형식: '## 진단'(T1~T6 각각 해당/해당 아님과 근거 한 줄), '## 지문'(고친 지문 전문, 문단 사이 빈 줄), '## 문항'(발문 '〈보기〉를 참고할 때, 윗글의 사상가들에 대한 ${S}의 평가로 적절하지 않은 것은?', 〈보기〉, ①~⑤), '## 정답'(번호 하나), '## 경쟁 선지'(번호와, 학생이 왜 틀렸다고 착각하는지·맞다고 판정하려면 〈보기〉의 어떤 과정을 따라가야 하는지 두 줄), '## 바꾼 곳'(지문·〈보기〉·선지에서 바꾼 문장마다 전/후 한 줄씩).`; }
  const prompt = `${head}
[원본 문항]
${isN ? ORIG_N : ORIG_G}
[설계도]
${isN ? BP_N : BP_G}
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
  await call(prompt, D, 'fix');
} else if (kind === 'ct') { // 줄이기
  const D = path.join(DIR, 'C' + n, 'trim'); const LIMIT = JSON.parse(rd(path.join(DIR, 'C' + n, 'limit.json'))).limit;
  const q = rd(path.join(DIR, 'C' + n, 'fix', 'fix-response.md'));
  const P = sec(q, '지문'), Q = q.match(/## 문항\s*\n([\s\S]*?)(?=\n## )/)[1].trim(), A = q.match(/## 정답\s*\n+([^\n]*)/)[1].trim(), C = q.match(/## 경쟁 선지\s*\n([\s\S]*?)(?=\n## )/)[1].trim();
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
  await call(prompt, D, 'trim');
} else if (kind === 'nf') { // 새 규칙 고치기
  const D = path.join(DIR, 'N' + n, 'fix'); const GD = path.join(DIR, 'N' + n, 'gen'); const T = topics()[n];
  const r = rd(path.join(GD, 'gen-response.md'));
  const P = sec(r, '지문'); const Q = r.match(/## 문항\s*\n([\s\S]*?)(?=\n## )/)[1].trim(), A = r.match(/## 정답\s*\n+([^\n]*)/)[1].trim(), C = r.match(/## 경쟁 선지\s*\n([\s\S]*?)(?=\n## |$)/)[1].trim();
  const agg = rd(path.join(DIR, 'r1', 'aggregate-out.md')); const folder = JSON.parse(rd(path.join(DIR, 'r1', 'KEY.json'))).find(k => k.key === 'NGEN' + n).folder;
  const s = agg.split('### ' + folder + ' ')[1].split('\n### ')[0]; const REASONS = s.split('\n').filter(l => l.startsWith('- r')).join('\n'); if (REASONS.split('\n').length !== 8) throw new Error('평가 이유 8줄 아님');
  const W = JSON.parse(rd(path.join(DIR, 'checks', 'NGEN' + n + '-warn.json'))); const WARN = Object.keys(W).length ? JSON.stringify(W, null, 1) : '경고 없음';
  const prompt = `너는 수능 국어 독서 영역 출제자다. [지문]과 [문항]은 쌍둥이 〈보기〉 문항이다. [평가 이유]는 블라인드 채점자의 의견이고, [점검 결과]는 규칙 점검에서 나온 경고다. [규칙]을 지키면서 한 번 고쳐라. 경고가 있는 곳을 먼저 고치고, 평가 이유는 규칙과 부딪치지 않는 것만 따른다. 특히 평가 이유가 '판단이 더 필요하다'고 해도 〈보기〉에 장면·인물·규정을 덧붙여 해결하지 않는다. 주제와 정답의 짜임은 그대로 둔다. 〈보기〉 크기 기준(경고선): 공백 포함 ${CAPS.CAP_CHARS}자, 바깥 문장 ${CAPS.CAP_SENT}개, 이름 붙은 인물 ${CAPS.CAP_ACTORS}명을 넘지 않게 한다.
${isN ? HUM : ''}
출력 형식: '## 진단'(경고·평가 이유마다 어느 규칙에 해당하는지 한 줄), '## 바꾼 곳', '## 사실-선지 표', '## 지문', '## 문항', '## 정답', '## 경쟁 선지', '## 점검'(4단계와 같은 JSON)
[원본 문항] ${isN ? ORIG_N : ORIG_G} [설계도] ${isN ? BP_N : BP_G} [규칙] ${RULES} [전형 문제 목록] ${CHK} [평가 이유] ${REASONS} [점검 결과] ${WARN} [지문] ${P} [문항] ${Q}

정답: ${A}

## 경쟁 선지
${C}`;
  await call(prompt, D, 'fix');
} else throw new Error('모르는 STEP ' + STEP);
