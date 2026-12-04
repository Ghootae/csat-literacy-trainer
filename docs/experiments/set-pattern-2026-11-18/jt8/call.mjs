// jt8 (2026-12-04): jt7/call.mjs 복사. 판 N16·D19, 공유 비용 장부(cost-ledger.jsonl)·STOP, 주제 다시 고르기(TR=-r2), 다시 쓰기(WR=-r2), 〈보기〉 문장표(B), 소재 이름 규칙(D19, D).
// 생성 gpt-6.2-sol, 개요 검토 gpt-6.1-sol. 사용(저장소 루트): PAN=N16|D19 STEP=o|r|o2|w|f [TR=-r2] [WR=-r2] node docs/experiments/set-pattern-2026-11-18/jt8/call.mjs
import fs from 'node:fs'; import path from 'node:path'; import { fileURLToPath } from 'node:url'; import { createRequire } from 'node:module';
const DIR = path.dirname(fileURLToPath(import.meta.url)); const require = createRequire(path.join(process.cwd(), 'package.json'));
let OpenAI; for (const p of ['openai', path.join(process.cwd(), 'packages/pipeline/node_modules/openai'), path.join(process.cwd(), 'packages/app/node_modules/openai')]) { try { OpenAI = require(p); OpenAI = OpenAI.default ?? OpenAI; break; } catch {} }
if (!OpenAI) throw new Error('openai 패키지를 찾지 못했습니다');
if (!process.env.OPENAI_API_KEY && fs.existsSync('.env')) for (const line of fs.readFileSync('.env', 'utf8').split('\n')) { const m = line.match(/^\s*([A-Z0-9_]+)\s*=\s*"?([^"\n]*)"?\s*$/); if (m && !process.env[m[1]]) process.env[m[1]] = m[2]; }
const PAN = process.env.PAN, STEP = process.env.STEP; const TR = process.env.TR || '', WR = process.env.WR || '';
if (!['N16', 'D19'].includes(PAN)) throw new Error('판 이름 오류');
const GEN_MODEL = 'gpt-6.2-sol', REVIEW_MODEL = 'gpt-6.1-sol', EFFORT = 'high';
const PRICE = { 'gpt-6.2-sol': [2, 10, 0.1], 'gpt-6.1-sol': [2, 10, 0.1] }; // $/1M: 입력, 출력, 캐시 입력
const MODEL = ['r'].includes(STEP) ? REVIEW_MODEL : GEN_MODEL;
const CAP = 3, STOP_AT = Number(process.env.STOP_AT || 2.9);
const cost = (m, u) => { const p = PRICE[m] || [0, 0, 0]; const c = u?.input_tokens_details?.cached_tokens || 0; return ((u.input_tokens - c) * p[0] + c * p[2] + u.output_tokens * p[1]) / 1e6; };
const LEDGER = path.join(DIR, 'cost-ledger.jsonl'), STOPF = path.join(DIR, 'STOP');
const total = () => fs.existsSync(LEDGER) ? fs.readFileSync(LEDGER, 'utf8').split('\n').filter(Boolean).reduce((a, l) => a + (JSON.parse(l).costUSD || 0), 0) : 0;
if (fs.existsSync(STOPF)) { console.log('STOP 파일 있음: 멈춤'); process.exit(3); }
let cum = total();
if (cum >= STOP_AT) { fs.writeFileSync(STOPF, `누적 $${cum.toFixed(3)} >= $${STOP_AT}\n`); console.log(`누적 $${cum.toFixed(2)} >= $${STOP_AT}: 두 판 멈춤(상한 $${CAP})`); process.exit(3); }
const R = n => fs.readFileSync(path.join(DIR, n), 'utf8').trim();
const D = path.join(DIR, PAN); fs.mkdirSync(D, { recursive: true }); const RD = f => fs.readFileSync(path.join(D, f), 'utf8').trim();
const RULES = R('RULES.txt'), E = R('E.txt'), ORIG = RD('ORIG.txt'), BP = RD('BP.md');
const FIELD = { N16: '인문', D19: '과학' }[PAN]; const CHAINON = PAN === 'D19', CALCON = PAN === 'D19'; const CHAIN = CHAINON ? R('CHAIN.txt') : '';
const BANNED = { N16: '노자형', D19: '약물형' }[PAN];
const banned = (() => { const t = R('banned-topics.md'); const i = t.indexOf('## ' + BANNED); const j = t.indexOf('\n## ', i + 3); return t.slice(i, j < 0 ? t.length : j).split('\n').filter(l => l.startsWith('- ')).map(l => l.slice(2).trim()).concat(fs.existsSync(path.join(D, 'banned-extra.md')) ? RD('banned-extra.md').split('\n').filter(l => l.startsWith('- ')).map(l => l.slice(2).trim()) : []).join('; '); })();
const TOPICRULE = "소재는 이름이 붙은 실제 현상·장치·기술·생명 과정·공정이다. 제목을 '○○의 원리', '○○ 과정', '○○ 기술' 꼴로 쓸 수 있고, 교과서나 백과사전에 그 이름의 항목이 있어야 한다. 계산·가정 상황은 그 실제 대상을 먼저 소개한 뒤 '다음 상황을 가정해 보자'로만 들어온다.";
const TOPIC = `분야는 ${FIELD}. 원본과 이 목록의 주제는 피한다: ${banned}. 고등학생이 처음 읽어도 낯설지 않은 소재를 고른다(규칙 E-12).` + (PAN === 'D19' ? ' 물리·화학·지구과학·생명·보건·환경 어느 분야든 된다. 약물 동태는 제외. ' + TOPICRULE : '');
const FACT = "실제 과학 가운데 네가 정의·관계를 확실히 아는 개념만 쓴다. 정의식은 학계 정의와 같게 쓰고, 단순화가 필요하면 〈보기〉 머리 문장에 '다른 조건은 고려하지 않는다'로 처리한다. 확실하지 않은 수치·관계는 쓰지 않는다. '보류', '확인 필요' 표시나 거절은 하지 않는다.";
const LOCK = "정답과 경쟁 선지의 역할 문장과 거짓 자리(개요 (9))는 설계도 H절과 같아야 한다. 검토 지적이나 검사 결과를 반영할 때 역할 문장, 거짓 자리, 거짓을 지우는 데 필요한 것(지문만 / 〈보기〉만 / 둘 다), 실제 판단 종류, 미끼, 정답·경쟁 선지 번호, 〈보기〉의 값은 바꾸지 않는다. 너무 쉽다는 지적은 설계도 D절이 막으라고 한 길(결론을 미리 묶은 문장 등)을 막는 방식으로 고친다.";
const OUTLINE_E = "(11) 표현 계획: [표현 규칙]의 용어표를 미리 낸다. 사슬·판정에 쓰지 않는 전문 디테일은 개요에 넣지 않는다(E-3).";
const WRITE_E = "지문은 [표현 규칙]을 지킨다. 출력 끝에 '## 용어표'와 '## 문장표'를 더한다.";
const BOGI = "〈보기〉의 단서·유보 문장(예: '모든 경우에 요구하지는 않는다', '~은 가려야 한다', '다른 조건에서는 달라질 수 있다')은 정답·경쟁 선지 판정에만 걸리게 쓴다. 출력 끝에 '## 〈보기〉 문장표'를 더한다: 〈보기〉 문장마다 (가) 그 문장을 쓰는 선지 번호 (나) 적절한 선지 가운데 이 문장 때문에 '적절하지 않다'고 읽힐 수 있는 선지가 있는지(있음/없음, 있으면 이유 한 줄). '있음'이 하나라도 있으면 그 문장이나 선지를 고친 뒤 표를 다시 적는다.";
const REDO = "지난 판은 위 점검에서 걸렸다. 같은 자리가 걸리지 않게 쓴다. 설계도 H절과 LOCK 은 그대로 지킨다.";
const RULESREF = CHAINON ? '[규칙]과 [사슬 규칙]' : '[규칙]'; const CH_MAT = CHAINON ? ` [사슬 규칙] ${CHAIN}` : '';
const sect = (t, h) => { const i = t.lastIndexOf(h); if (i < 0) throw new Error(h + ' 없음'); return t.slice(i).trim(); };
const bpSecs = letters => { const t = BP.split('\n'); const idx = t.map((l, i) => [l, i]).filter(([l]) => /^## [A-I]\./.test(l)); const out = []; idx.forEach(([l, i], k) => { if (letters.includes(l[3])) out.push(t.slice(i, k + 1 < idx.length ? idx[k + 1][1] : t.length).join('\n').trim()); }); return out.join('\n\n'); };
let prompt, out, need, inputs;
const BASEIN = ['ORIG.txt (' + PAN + ')', 'BP.md (설계도 BP-gen.md 전문)', '../RULES.txt (jt5 RULES: 2절+7절 표+8절)'].concat(CHAINON ? ['../CHAIN.txt'] : []);
if (STEP === 'o') { out = `outline${TR}.md`; need = '## 개요'; inputs = BASEIN.concat(['../E.txt (표현 규칙 E 전문)', '../banned-topics.md 의 판 목록(주제 이름만)'], TR ? [PAN + '/banned-extra.md'] : []);
  prompt = `너는 수능 국어 독서 영역(${FIELD}) 출제자다. [원본 문항]은 수능 기출이고, [설계도]는 이 문항의 생성용 설계도다(정답 생성 원리 B절, 선지 역할 C절, 지문 조건 D절, 〈보기〉 조건 E절, 옮길 뼈대 F절, 원문 짜임 G절, 정답·경쟁 선지 분해 H절, 〈보기〉 크기 I절). ${RULESREF}을 지킨다. 주제는 다음과 같다: ${TOPIC}
지금은 지문과 문항을 쓰지 않는다. 쓰기 전에 개요만 짠다. 개요에는 다음을 모두 넣는다.
(1) 주제와 개념: 고른 주제, 설계도 F절 뼈대를 이 주제에서 무엇으로 옮기는지(개념마다 한 줄), 왜 이 주제가 F절을 만족하는지.${PAN === 'D19' ? ' 두 칸을 더한다: "제목(○○의 원리/과정/기술 꼴)", "이 이름이 실제로 쓰이는 곳(교과·분야)".' : ''}
(2) 원문 칸 대응표: 원문 문단 역할(G절)마다 쌍둥이 문단이 무엇을 쓰는지. 설계도 D절의 '갖출 것'을 어디에 두고 '말하면 안 될 것'을 어떻게 피하는지.
(3) 〈보기〉 계획: 설계도 E·I절대로(줄 것 / 주지 말 것, 크기).${CALCON ? ' 값이 있으면 계산이 간단하게.' : ''}
${CALCON ? '(4) 계산표(계산이 있으면): 대상마다 재료 → 중간값 → 결과값 → 그 뜻. 설계도 H절의 미끼가 이 값에서 실제로 작동하는지 한 줄.\n' : ''}(5) 정답 설계: 설계도 H절의 역할 문장·거짓 자리·미끼를 이 주제에서 무엇으로 옮기는지, 정답 시비 위험과 막는 문장.
(6) 경쟁 선지 설계: 설계도 H절의 경쟁 선지 역할과 실제 판단 종류를 이 주제에서 무엇으로 옮기는지, 경쟁 선지 판정이 정답 판정을 대신하지 않는 이유.
(7) 정답 선지 초안 한 문장(설계도 H절의 문법 꼴).
(8) 확인할 사실 목록: 정의식·관계마다 근거와 확실도(확실 / 대체로 / 불확실).
(9) 정답·경쟁 선지 분해표: 두 선지마다 조각 명제 · 출처(지문 몇째 문단 / 〈보기〉) · 참/거짓 · 역할 문장 · 거짓 자리 · 그 거짓을 지우는 데 필요한 것(지문만 / 〈보기〉만 / 둘 다) · 실제 판단 종류. 설계도 H절과 나란히 적고 같은지 한 줄로 밝힌다.
(10) 나머지 세 선지: 각각 쓰는 〈보기〉 정보와 지문 문장 한 줄, 〈보기〉 없이 지문만으로 풀리지 않는 이유 한 줄, 묻는 판단 한 줄. 다섯 선지가 묻는 판단이 서로 겹치지 않음을 표로 보인다.
${OUTLINE_E}
출력 형식: '## 개요' 아래 (1)~(10) 절.
${FACT}
[원본 문항] ${ORIG} [설계도] ${BP} [규칙] ${RULES}${CH_MAT} [표현 규칙] ${E}`;
} else if (STEP === 'r') { out = `outline-review${TR}.md`; need = '## 결론'; inputs = [PAN + `/outline${TR}.md ## 개요`, 'BP.md B·C·D·F·G·H·I절', 'ORIG.txt']; const OL = sect(RD(`outline${TR}.md`), '## 개요');
  prompt = `너는 수능 국어 독서 영역(${FIELD}) 문항 검토자다. 아래 [개요]는 다른 출제자가 지문을 쓰기 전에 짠 개요다. 개요를 고치지 말고 판정과 제안만 적는다. 질문마다 '통과 / 고칠 것 / 판단 못 함'과 이유 두세 줄, 고칠 것이면 제안 하나.
Q1 뼈대: 개요가 설계도 F절 뼈대를 이 주제에서 빠짐없이 옮겼는가? 지문이 학생이 이어야 할 고리를 한 문장으로 이미 이어 주지 않는가?
Q2 정답 거짓 자리: 정답의 거짓이 설계도 H절의 거짓 자리와 같고, 지우는 데 필요한 것이 H절과 같은가? 그보다 쉬운 길(〈보기〉 겉모양만, 지문 한 문장만)로 지워지지 않는가?
${CALCON ? 'Q3 미끼·계산: 개요 (4) 계산표가 맞는가(직접 계산해 대조)? 설계도 H절의 미끼가 이 값에서 실제로 작동하는가?' : 'Q3 미끼: 설계도 H절의 미끼가 이 개요에서 실제로 작동하는가?'}
Q4 경쟁 선지: 설계도 H절의 실제 판단 종류와 같은 판단을 요구하는가? 경쟁 선지 판정만으로 정답 정오가 드러나지 않는가?
Q5 사실: 정의식·관계가 실제 과학과 맞는가? 맞음 / 과장·단순화 / 틀림 / 확인 못 함. 네가 확실히 아는 것만 '맞음/틀림'.
Q6 짜임: 원본 G절과 맞는가? 나열로 읽힐 문단이 있는가?
Q7 나머지 셋: 각 선지가 〈보기〉 정보와 지문 문장을 실제로 써야 판정되는가? 〈보기〉 없이 지문만으로 풀리는 선지가 둘 이상인가? 다섯 선지 가운데 같은 판단을 묻는 둘이 있는가?
Q8 분해표: 개요 (9)의 역할 문장·거짓 자리·실제 판단 종류가 설계도 H절과 같은가?
${PAN === 'D19' ? "Q9 소재: 소재가 이름 붙은 실제 현상·장치·기술·생명 과정·공정인가? 교과서·백과사전에 그 이름의 항목이 있는가? 아니면 결론을 '주제를 바꿔야 함'으로 한다.\n" : ''}출력 형식: 맨 위 '## 결론'(그대로 써도 됨 / 고친 뒤 써야 함 / 주제를 바꿔야 함), 이어서 '## Q1'~'## Q8'${PAN === 'D19' ? ", '## Q9'" : ''}.
[개요] ${OL} [설계도] ${bpSecs('BCDFGHI')} [원본 문항] ${ORIG}`;
} else if (STEP === 'o2') { out = 'outline2.md'; need = '## 개요'; inputs = BASEIN.concat(['../E.txt', PAN + `/outline${TR}.md ## 개요`, PAN + `/outline-review${TR}.md`, '../banned-topics.md 의 판 목록(주제 이름만)']); const OL = sect(RD(`outline${TR}.md`), '## 개요'), RV = RD(`outline-review${TR}.md`);
  prompt = `너는 수능 국어 독서 영역 출제자다. [개요]는 네가 짠 개요이고, [검토]는 다른 검토자의 판정이다. 검토의 '고칠 것'마다 고치고, 고치지 않는 것은 이유를 적는다. 결론이 '주제를 바꿔야 함'이면 ${TOPIC} 범위 안에서 제도를 바꿔도 되지만, 정답·경쟁 선지의 역할과 거짓 자리는 바꾸지 않고 개요 (1)~(10)을 모두 다시 쓴다. 개요만 낸다.
${LOCK} ${FACT}
출력 형식: '## 검토 대응'(Q1~Q8 한 줄씩), '## 개요'((1)~(10)).
[원본 문항] ${ORIG} [설계도] ${BP} [규칙] ${RULES}${CH_MAT} [개요] ${OL} [검토] ${RV} [표현 규칙] ${E}`;
} else if (STEP === 'w') { out = `draft${WR}.md`; need = '## 지문'; inputs = BASEIN.concat(['../E.txt', PAN + '/outline2.md 의 마지막 ## 개요'], WR ? [PAN + '/rewrite-input.txt (지난 판 struct-check-final.md 실패 줄·dispute-final.md 성립 이의)'] : []); const OL = sect(RD('outline2.md'), '## 개요');
  const LEN = CALCON ? '지문 문단 수·길이는 원본 수준(공백 포함 1,600~2,100자).' : '지문 문단 수는 원본 수준. 지문 길이는 원본의 0.9~1.1배(공백 뺀 글자 수).';
  prompt = `너는 수능 국어 독서 영역(${FIELD}) 출제자다. [개요]대로 지문 한 편과 〈보기〉 문항 하나를 쓴다. 개요에 없는 개념·사실은 더하지 않는다. ${LEN} 설계도 D절의 '갖출 것'을 갖추고 '말하면 안 될 것'을 쓰지 않는다. 〈보기〉는 설계도 E·I절대로 쓰고, 표가 있으면 마크다운 표로. 발문은 원본 문항과 같은 꼴. 정답 선지는 개요 (7)의 문법 꼴과 (9)의 조각을 지킨다. 나머지 네 선지는 판단 하나씩, 단순하게, 서로 다른 판단. ${WRITE_E} ${BOGI}${WR ? ' ' + REDO : ''}
${LOCK} ${FACT}
출력 형식: '## 지문'(문단 사이 빈 줄 하나), '## 문항'(발문, 〈보기〉, ①~⑤), '## 정답'(번호 하나), '## 경쟁 선지'(번호와 두 줄), '## 분해표'${CALCON ? ", '## 계산표'(계산이 있으면: 대상마다 재료 → 중간값 → 결과값 → 뜻)" : ''}
[원본 문항] ${ORIG} [설계도] ${BP} [규칙] ${RULES}${CH_MAT} [개요] ${OL} [표현 규칙] ${E}${WR ? ' [지난 판 점검 결과] ' + RD('rewrite-input.txt') : ''}`;
} else if (STEP === 'f') { out = `final${WR}.md`; need = '## 지문'; inputs = ['../RULES.txt', '../E.txt', PAN + `/draft${WR}.md ## 지문·## 문항·## 분해표` + (CALCON ? '·## 계산표' : ''), PAN + `/check${WR}.md`, PAN + `/struct-check${WR}.md`].concat(CALCON ? [PAN + `/calc${WR}.md (계산 검산)`] : []); const dr = RD(`draft${WR}.md`);
  const g = (h, req = true) => { const m = dr.match(new RegExp(h + '\\s*\\n([\\s\\S]*?)(?=\\n## |$)')); if (!m) { if (req) throw new Error(h + ' 없음'); return ''; } return m[1].trim(); };
  const calcT = CALCON ? g('## 계산표', false) : ''; const calcV = CALCON && fs.existsSync(path.join(D, `calc${WR}.md`)) ? RD(`calc${WR}.md`) : ''; const mm = fs.existsSync(path.join(D, `calc-mismatch${WR}.txt`)) ? RD(`calc-mismatch${WR}.txt`) : '';
  prompt = `너는 수능 국어 독서 영역 출제자다. [지문]과 [문항]은 네가 쓴 것이고, [검사]와 [구조 점검]은 다른 검사자의 결과다. 문장 표현만 고친다. 제도·사실·칸 구성·정답 번호·선지 역할은 바꾸지 않는다. 검사가 정답 시비나 다른 풀이 길을 지적했으면 그것을 막는 표현을 고르고, 근거를 한 문장에 몰아 쓰지 않는다. 사실이 '틀림'·'과장'이면 범위를 좁히거나 뺀다. 구조 점검에서 실패한 항목은 역할 문장·거짓 자리를 바꾸지 않는 범위에서 근거 배치·표현으로 고친다. 고칠 것이 없으면 그대로 낸다.${CALCON ? ' 〈보기〉의 값과 계산표는 바꾸지 않는다. 계산 불일치가 있으면 지문 정의식·예시 표현을 계산표에 맞게 고친다.' : ''} ${WRITE_E} ${BOGI}
${LOCK}
출력 형식: '## 바꾼 곳'(바꾼 문장 전후, 이유 한 줄), '## 지문', '## 문항', '## 정답', '## 경쟁 선지', '## 분해표'${CALCON ? ", '## 계산표'" : ''}
[규칙] ${RULES} [지문] ${g('## 지문')} [문항] ${g('## 문항')} [분해표] ${g('## 분해표')}${calcT ? ' [계산표] ' + calcT : ''} [검사] ${RD(`check${WR}.md`)} [구조 점검] ${RD(`struct-check${WR}.md`)}${calcV ? ' [계산 검산] ' + calcV + (mm ? '\n계산 불일치: ' + mm : '\n계산 불일치: 없음') : ''} [표현 규칙] ${E}`;
} else throw new Error('STEP 오류');
const TAG = ['o', 'r', 'o2'].includes(STEP) ? TR : WR; const NAME = STEP + TAG;
fs.writeFileSync(path.join(D, NAME + '-prompt.md'), prompt);
fs.appendFileSync(path.join(D, 'inputs.md'), `## ${NAME} (${MODEL})\n` + inputs.map(x => '- ' + x).join('\n') + '\n\n');
const t0 = Date.now(); console.log(`[${PAN}/${STEP}] 호출 중 (${MODEL}, ${EFFORT}) 누적 $${cum.toFixed(2)}`);
let dropped = null, res;
const client = new OpenAI({ maxRetries: 0, timeout: 60 * 60 * 1000 });
const call = opts => client.responses.stream({ model: MODEL, ...opts, input: [{ role: 'user', content: prompt }] }).finalResponse();
try { res = await call({ reasoning: { effort: EFFORT } }); }
catch (e) { if (e.status === 400 && /reasoning|effort|unsupported/i.test(String(e.message))) { dropped = `reasoning.effort (${String(e.message).slice(0, 160)})`; res = await call({}); } else { fs.writeFileSync(path.join(D, NAME + '-error.txt'), String(e.stack || e)); console.log('실패:', String(e.message).slice(0, 300)); process.exit(2); } }
fs.writeFileSync(path.join(D, out), res.output_text);
const up = path.join(D, 'usage.json'); const log = fs.existsSync(up) ? JSON.parse(fs.readFileSync(up, 'utf8')) : [];
const c = cost(MODEL, res.usage); log.push({ step: NAME, model: res.model, seconds: Math.round((Date.now() - t0) / 1000), optionDropped: dropped, costUSD: c, usage: res.usage }); fs.writeFileSync(up, JSON.stringify(log, null, 2));
fs.appendFileSync(LEDGER, JSON.stringify({ time: new Date().toISOString(), pan: PAN, step: NAME, model: res.model, input_tokens: res.usage.input_tokens, cached_tokens: res.usage.input_tokens_details?.cached_tokens || 0, output_tokens: res.usage.output_tokens, costUSD: c }) + '\n');
cum = total() - c;
console.log(`[${PAN}/${STEP}] 완료 ${Math.round((Date.now() - t0) / 1000)}초 $${c.toFixed(3)} (누적 $${(cum + c).toFixed(2)})`, JSON.stringify(res.usage));
if (!res.output_text.includes(need)) { fs.writeFileSync(path.join(D, NAME + '-FORMAT-FAIL.txt'), `${need} 없음`); console.log(`형식 실패: ${need} 없음 → 이 판 멈춤`); process.exit(4); }
