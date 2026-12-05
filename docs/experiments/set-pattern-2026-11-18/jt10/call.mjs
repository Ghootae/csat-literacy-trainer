// jt10 (2026-12-05): jt9/call.mjs 복사. 다시 쓰기(rw, GS12·BL), 과학 주제부터(PL10, 기준 절차 12-05 고친 판).
// jt9 설명: 판 GS12·BL·PL10, 설계도 쓰기(bp1~bp3, jt5 1a), 기준 절차 v2(A~G), 정답 근거 다듬기(g).
// 생성 gpt-6.2-sol, 검토(bp2·r) gpt-6.1-sol. 사용(저장소 루트): PAN=GS12|BL|PL10 STEP=bp1|bp2|bp3|o|r|o2|w|f|g [TR=-r2] [WR=-r2] [CAND=문서] node docs/experiments/set-pattern-2026-11-18/jt9/call.mjs
import fs from 'node:fs'; import path from 'node:path'; import { fileURLToPath } from 'node:url'; import { createRequire } from 'node:module';
const DIR = path.dirname(fileURLToPath(import.meta.url)); const require = createRequire(path.join(process.cwd(), 'package.json'));
let OpenAI; for (const p of ['openai', path.join(process.cwd(), 'packages/pipeline/node_modules/openai'), path.join(process.cwd(), 'packages/app/node_modules/openai')]) { try { OpenAI = require(p); OpenAI = OpenAI.default ?? OpenAI; break; } catch {} }
if (!OpenAI) throw new Error('openai 패키지를 찾지 못했습니다');
if (!process.env.OPENAI_API_KEY && fs.existsSync('.env')) for (const line of fs.readFileSync('.env', 'utf8').split('\n')) { const m = line.match(/^\s*([A-Z0-9_]+)\s*=\s*"?([^"\n]*)"?\s*$/); if (m && !process.env[m[1]]) process.env[m[1]] = m[2]; }
const PAN = process.env.PAN, STEP = process.env.STEP; const TR = process.env.TR || '', WR = process.env.WR || '';
if (!['GS12', 'BL', 'PL10'].includes(PAN)) throw new Error('판 이름 오류');
const GEN_MODEL = 'gpt-6.2-sol', REVIEW_MODEL = 'gpt-6.1-sol', EFFORT = 'high';
const PRICE = { 'gpt-6.2-sol': [2, 10, 0.1], 'gpt-6.1-sol': [2, 10, 0.1] }; // $/1M: 입력, 출력, 캐시 입력
const MODEL = ['r', 'bp2'].includes(STEP) ? REVIEW_MODEL : GEN_MODEL;
const CAP = 2.5, STOP_AT = Number(process.env.STOP_AT || 2.4);
const cost = (m, u) => { const p = PRICE[m] || [0, 0, 0]; const c = u?.input_tokens_details?.cached_tokens || 0; return ((u.input_tokens - c) * p[0] + c * p[2] + u.output_tokens * p[1]) / 1e6; };
const LEDGER = path.join(DIR, 'cost-ledger.jsonl'), STOPF = path.join(DIR, 'STOP');
const total = () => fs.existsSync(LEDGER) ? fs.readFileSync(LEDGER, 'utf8').split('\n').filter(Boolean).reduce((a, l) => a + (JSON.parse(l).costUSD || 0), 0) : 0;
if (fs.existsSync(STOPF)) { console.log('STOP 파일 있음: 멈춤'); process.exit(3); }
let cum = total();
if (cum >= STOP_AT) { fs.writeFileSync(STOPF, `누적 $${cum.toFixed(3)} >= $${STOP_AT}\n`); console.log(`누적 $${cum.toFixed(2)} >= $${STOP_AT}: 세 판 멈춤(상한 $${CAP})`); process.exit(3); }
const R = n => fs.readFileSync(path.join(DIR, n), 'utf8').trim();
const D = path.join(DIR, PAN); fs.mkdirSync(D, { recursive: true }); const RD = f => fs.readFileSync(path.join(D, f), 'utf8').trim();
const RULES = R('RULES.txt'), E = R('E.txt'), ORIG = RD('ORIG.txt');
const BPSTEP = STEP.startsWith('bp'); const BP = BPSTEP || STEP === 'rw' ? '' : RD('BP.md');
const FIX = "고칠 것:\n(가) 개념어를 처음 설명한 뒤에는 바로 그 개념이 실제로 무엇을 가리키는지 구체적인 사례로 보인다. [원본]이 개념을 설명하고 사례를 드는 정도를 기준으로 삼는다. 개념어를 다른 개념어로만 설명하는 문장을 남기지 않는다.\n(나) 지문이 독자에게 '~을 구별해야 한다', '먼저 ~을 정한다'처럼 주의를 지시하거나 뒤에 나올 판단을 귀띔하는 문장을 쓰지 않는다. 지문은 대상과 제도를 설명하고, 구별은 학생이 하게 둔다.\n(다) 〈보기〉의 사건은 처음 읽는 사람이 상황을 그릴 수 있게, 누가 왜 무엇을 했고 그 결과가 어떤지 시간 순서대로 쓴다. 판정에 필요한 사실을 숨기려고 이유나 결과를 생략하지 않는다. 정답·경쟁 선지가 학생에게 맡기는 판단(어느 쪽에 해당하는지, 허용되는지)은 〈보기〉가 말하지 않는다.\n(라) 사람·사물·기관을 주어로 쓰고, 절차를 나타내는 추상 명사를 주어로 쌓지 않는다. 예외의 예외를 한 문장에 담지 않는다.";
const SAY = "말하는 방식은 [문체 견본]의 기출 지문을 따른다(내용은 가져오지 않는다).";
const REWRITE = "너는 수능 국어 독서 영역 출제자다. [지문]과 [문항]은 다른 출제자가 쓴 것이다. 문항의 논리는 맞지만, 지문과 〈보기〉가 실제 사람이 처음 읽기에 함축적이고 추상적이라 잘 읽히지 않는다. 지문과 〈보기〉의 말하는 방식을 고쳐 다시 쓴다.\n지킬 것: 발문, ①~⑤ 선지 문장, 정답·경쟁 선지 번호와 다섯 선지의 정오는 그대로 둔다. 선지가 쓰는 지문 내용과 〈보기〉의 사실·수치는 모두 남긴다(표현은 바꿔도 된다). 개념·사실을 새로 더하지 않는다. 지문 길이는 지금 판의 0.9~1.1배, 문단 수는 같게.\n고칠 것:\n(가) 개념어를 처음 설명한 뒤에는 바로 그 개념이 실제로 무엇을 가리키는지 구체적인 사례로 보인다. [원본]이 개념을 설명하고 사례를 드는 정도를 기준으로 삼는다. 개념어를 다른 개념어로만 설명하는 문장을 남기지 않는다.\n(나) 지문이 독자에게 '~을 구별해야 한다', '먼저 ~을 정한다'처럼 주의를 지시하거나 뒤에 나올 판단을 귀띔하는 문장을 쓰지 않는다. 지문은 대상과 제도를 설명하고, 구별은 학생이 하게 둔다.\n(다) 〈보기〉의 사건은 처음 읽는 사람이 상황을 그릴 수 있게, 누가 왜 무엇을 했고 그 결과가 어떤지 시간 순서대로 쓴다. 판정에 필요한 사실을 숨기려고 이유나 결과를 생략하지 않는다. 정답·경쟁 선지가 학생에게 맡기는 판단(어느 쪽에 해당하는지, 허용되는지)은 〈보기〉가 말하지 않는다.\n(라) 사람·사물·기관을 주어로 쓰고, 절차를 나타내는 추상 명사를 주어로 쌓지 않는다. 예외의 예외를 한 문장에 담지 않는다.\n말하는 방식은 [문체 견본]의 기출 지문을 따른다(내용은 가져오지 않는다).\n출력: '## 지문', '## 문항'(발문·〈보기〉·①~⑤), '## 바꾼 곳'(문장마다 전 → 후 한 줄, (가)~(라) 중 어느 것인지).";
const PRIORITY = R('PRIORITY.txt'), TITLES = R('TITLES.txt'), STYLE = R(`style-${ { GS12: 'H', BL: 'L', PL10: 'S' }[PAN] }.md`); const STYLEF = `../style-${ { GS12: 'H', BL: 'L', PL10: 'S' }[PAN] }.md`;
const NEWTOPIC = '주제는 그 분야의 교과서·백과사전에 실제로 설명되는 현상·기술이고, 평가원이 독서 지문으로 낼 만한 것(교과와 이어지고 배울 가치가 있는 원리)이어야 한다. 이름을 붙일 수 있다는 것만으로는 안 된다. 사슬의 관계는 그 분야의 실제 원리여야 하고, 지문이 \'~라고 하자\'로 새로 세운 관계로 사슬을 잇지 않는다.';
const FIELD = { GS12: '인문', BL: '사회(법)', PL10: '과학' }[PAN]; const CHAINON = PAN === 'PL10', POS = PAN === 'PL10'; const CHAIN = CHAINON ? R('CHAIN.txt') : '';
const banned = (() => { const li = t => t.split('\n').filter(l => l.startsWith('- ')).map(l => l.slice(2).trim()); return li(R('banned-topics.md')).concat(fs.existsSync(path.join(D, 'banned-extra.md')) ? li(RD('banned-extra.md')) : []).join('; '); })();
const TOPICRULE = "소재는 이름이 붙은 실제 현상·장치·기술·생명 과정·공정이다. 제목을 '○○의 원리', '○○ 과정', '○○ 기술' 꼴로 쓸 수 있고, 교과서나 백과사전에 그 이름의 항목이 있어야 한다. 계산·가정 상황은 그 실제 대상을 먼저 소개한 뒤 '다음 상황을 가정해 보자'로만 들어온다.";
const TOPIC = `분야는 ${FIELD}. 원본과 이 목록의 주제는 피한다: ${banned}. 고등학생이 처음 읽어도 낯설지 않은 소재를 고른다(규칙 E-12).` + (PAN === 'PL10' ? ' ' + TOPICRULE : '') + (PAN === 'BL' ? ' 실제로 있는 법·제도만 쓴다(가상 조례 금지).' : '') + (PAN === 'PL10' ? ' ' + NEWTOPIC : '');
const FACT = "실제 과학 가운데 네가 정의·관계를 확실히 아는 개념만 쓴다. 정의식은 학계 정의와 같게 쓰고, 단순화가 필요하면 〈보기〉 머리 문장에 '다른 조건은 고려하지 않는다'로 처리한다. 확실하지 않은 수치·관계는 쓰지 않는다. '보류', '확인 필요' 표시나 거절은 하지 않는다.";
const LOCK = "정답과 경쟁 선지의 역할 문장과 거짓 자리(개요 (9))는 설계도 H절과 같아야 한다. 검토 지적이나 검사 결과를 반영할 때 역할 문장, 거짓 자리, 거짓을 지우는 데 필요한 것(지문만 / 〈보기〉만 / 둘 다), 실제 판단 종류, 미끼, 정답·경쟁 선지 번호, 〈보기〉의 값은 바꾸지 않는다. 너무 쉽다는 지적은 설계도 D절이 막으라고 한 길(결론을 미리 묶은 문장 등)을 막는 방식으로 고친다. 설계도 H절의 '비교 축'도 바꾸지 않는다.";
const OUTLINE_E = "(11) 표현 계획: [표현 규칙]의 용어표를 미리 낸다. 사슬·판정에 쓰지 않는 전문 디테일은 개요에 넣지 않는다(E-3).";
const WRITE_E = "지문은 [표현 규칙]을 지킨다. 출력 끝에 '## 용어표'와 '## 문장표'를 더한다.";
const EVENTS = "〈보기〉의 사건 수와 선지 배분은 설계도 I절(원본)을 따른다. 사건이 둘 이상이면 사건마다 여러 선지가 그 사건을 다르게 판단한다. 〈보기〉의 단서·유보 문장은 정답·경쟁 선지 판정에만 걸리게 쓴다.";
const CHAINW = "다섯 선지는 앞부분 사슬을 함께 써도 된다. 마지막 고리(어느 성질·결과로 잇는가)는 선지마다 다르게 한다.";
const AXIS = "H절 끝에 '비교 축'을 적는다. 정답이 닮은 짝 가르기면 학생이 대조해야 하는 둘, 둘이 겉으로 같은 점(미끼가 되는 공통점), 실제로 다른 점(정오가 갈리는 점)을 한 줄씩. 정답이 사슬이면 건너뛰면 틀리는 중간 고리와, 그 고리를 건너뛰는 지름길이 왜 그럴듯한지 한 줄씩. 방식(닮은 짝 / 사슬)을 먼저 적는다.";
const POSNOTE = POS ? "\n원본 발문은 긍정 발문(가장 적절한 것)이다. B절에 '발문: 가장 적절한 것'을 적는다." : '';
const needAI = t => ['A. 한 줄 설계', 'B.', 'C.', 'D.', 'E.', 'F.', 'G.', 'H.', 'I. 〈보기〉 크기'].filter(h => !new RegExp('^## ' + h.replace(/[.〈〉]/g, m => '\\' + m), 'm').test(t));
const REDO = "지난 판은 위 점검에서 걸렸다. 같은 자리가 걸리지 않게 쓴다. 설계도 H절과 LOCK 은 그대로 지킨다.";
const RULESREF = CHAINON ? '[규칙]과 [사슬 규칙]' : '[규칙]'; const CH_MAT = CHAINON ? ` [사슬 규칙] ${CHAIN}` : '';
const sect = (t, h) => { const i = t.lastIndexOf(h); if (i < 0) throw new Error(h + ' 없음'); return t.slice(i).trim(); };
const bpSecs = letters => { const t = BP.split('\n'); const idx = t.map((l, i) => [l, i]).filter(([l]) => /^## [A-I]\./.test(l)); const out = []; idx.forEach(([l, i], k) => { if (letters.includes(l[3])) out.push(t.slice(i, k + 1 < idx.length ? idx[k + 1][1] : t.length).join('\n').trim()); }); return out.join('\n\n'); };
let prompt, out, need, inputs;
const BASEIN = ['ORIG.txt (' + PAN + ')', PAN + '/bp-api/BP-gen.md 전문(= BP.md)', '../RULES.txt (jt5 RULES: 2절+7절 표+8절)'].concat(CHAINON ? ['../CHAIN.txt'] : []);
if (STEP === 'rw') { out = 'rewrite.md'; need = '## 지문'; inputs = [PAN + '/prev.md ## 지문·## 문항 (= jt9 chosen)', PAN + '/ORIG.txt 의 지문', STYLEF, '../E.txt'];
  const pv = RD('prev.md'); const g = h => { const m = pv.match(new RegExp(h + '\\s*\\n([\\s\\S]*?)(?=\\n## |$)')); if (!m) throw new Error(h + ' 없음'); return m[1].trim(); };
  const op = ORIG.slice(ORIG.indexOf('## 지문') + 5, ORIG.indexOf('## 문항')).trim();
  prompt = `${REWRITE}\n[지문] ${g('## 지문')}\n[문항] ${g('## 문항')}\n[원본] ${op}\n[문체 견본] ${STYLE}\n[표현 규칙] ${E}`;
} else if (BPSTEP) {
  const R8 = R('RULES8.txt'), EX1 = R('EX1.txt'), EX2 = R('EX2.txt'), EX3 = R('EX3.txt'); const B = f => RD('bp-api/' + f);
  fs.mkdirSync(path.join(D, 'bp-api'), { recursive: true });
  if (STEP === 'bp1') { out = 'bp-api/c1.md'; need = 'AI'; inputs = ['ORIG.txt (' + PAN + ')', '../RULES8.txt (규칙 8절)', '../EX1.txt (공시 12 설계도, jt 출력 언급 뺌)', '../EX2.txt (노자 16 설계도)', '../EX3.txt (jt5/bp-api/BP-gen.md 약물 19 설계도)'];
    prompt = `너는 수능 국어 독서 영역 출제 연구자다. [원본 문항]은 수능 기출이다. 이 문항의 쌍둥이(주제가 다른 같은 짜임의 문항)를 만들 수 있게 생성용 설계도를 쓴다. [형식 예시]는 다른 세 기출(법, 인문, 과학)의 설계도다. 같은 절(A~I)과 같은 깊이로 쓰되, 내용은 이 원본에서만 끌어낸다. 정답은 원본 문항을 직접 풀어 확인한다.
H절은 [규칙] 8절의 선지 분해 절차를 따른다: 정답·경쟁 선지를 조각 명제로 쪼개고 → 조각마다 출처(지문 몇째 문단 / 〈보기〉)·참거짓 → 거짓 자리 → 추상 구조 → 역할 문장 → 거짓을 지우는 데 필요한 것(지문만 / 〈보기〉만 / 둘 다) → 실제 판단 종류(겉모양이 아니라 학생이 내리는 판단) → 미끼(정답 착각이 자연스러운 이유, 규칙 8-13대로 겹마다 따로). 경쟁 선지는 '맞는데 틀려 보이는 선지' 하나를 골라 같은 방식으로 쪼갠다. 계산이 있으면 대상마다 계산을 적는다. ${AXIS}
I절은 〈보기〉 크기(표면 행·칸 수, 머리 문장 수; 이야기면 인물·사건·문장·글자 수)와 칸·사건 → 선지 대응을 적는다.${POSNOTE}
출력 형식: '## A. 한 줄 설계' ~ '## I. 〈보기〉 크기'.
[원본 문항] ${ORIG} [규칙] ${R8} [형식 예시 1: 공시 12 설계도] ${EX1} [형식 예시 2: 노자 16 설계도] ${EX2} [형식 예시 3: 약물 19 설계도] ${EX3}`;
  } else if (STEP === 'bp2') { out = 'bp-api/c2.md'; need = '## 결론'; inputs = [PAN + '/bp-api/c1.md', 'ORIG.txt'];
    prompt = `너는 수능 국어 독서 영역 출제 연구자다. [설계도]는 다른 연구자가 [원본 문항]을 보고 쓴 생성용 설계도다. 원본을 직접 풀어 보고, 고치지 말고 판정과 제안만 적는다. 질문마다 '통과 / 고칠 것' + 이유 두세 줄 + 고칠 것이면 제안 하나.
P1 정답·계산: 설계도가 적은 정답 번호·계산이 원본과 맞는가?
P2 거짓 자리: 정답의 거짓 자리와 '지우는 데 필요한 것'이 원본에서 실제로 그러한가? 더 정확한 자리가 있는가?
P3 미끼: 정답 착각이 자연스러운 이유가 원본 〈보기〉에서 실제로 작동하는 것인가? 빠진 미끼가 있는가?
P4 경쟁 선지: 고른 선지가 원본에서 가장 '맞는데 틀려 보이는' 선지인가? 실제 판단 종류가 겉모양이 아니라 학생이 내리는 판단으로 적혔는가?
P5 옮길 뼈대(F절): 주제를 바꿔도 남아야 할 것과 원본 고유의 것을 섞지 않았는가? 쌍둥이가 이 절만 보고 같은 짜임을 만들 수 있는가?
P6 지문 금지(D절): 쌍둥이가 쉬워지는 길(결론을 묶은 문장, 사슬 전체 예시 등)을 막았는가?
P7 비교 축: 원본 정답 판정에 실제로 그 대조(또는 그 중간 고리)가 필요한가? 더 정확한 축이 있는가?${POSNOTE}
출력: '## 결론'(그대로 써도 됨 / 고친 뒤 써야 함), '## P1'~'## P6', '## P7'.
[설계도] ${B('c1.md')} [원본 문항] ${ORIG}`;
  } else if (STEP === 'bp3') { out = 'bp-api/c3.md'; need = 'AI'; inputs = [PAN + '/bp-api/c1.md', PAN + '/bp-api/c2.md', 'ORIG.txt', '../RULES8.txt'];
    prompt = `[설계도]는 네가 쓴 것, [검토]는 다른 연구자의 판정이다. '고칠 것'마다 고치고, 고치지 않는 것은 이유를 한 줄 적는다. 원본을 다시 풀어 확인한다. 출력: '## 검토 대응'(P1~P7 한 줄씩), 이어서 A~I 절 전체.
[설계도] ${B('c1.md')} [검토] ${B('c2.md')} [원본 문항] ${ORIG} [규칙] ${R8}`;
  } else throw new Error('STEP 오류');
} else if (STEP === 'o') { out = `outline${TR}.md`; need = '## 개요'; inputs = BASEIN.concat(['../E.txt (표현 규칙 E 전문)', '../banned-topics.md 의 판 목록(주제 이름만)'], TR ? [PAN + '/banned-extra.md'] : []);
  prompt = `너는 수능 국어 독서 영역(${FIELD}) 출제자다. [원본 문항]은 수능 기출이고, [설계도]는 이 문항의 생성용 설계도다(정답 생성 원리 B절, 선지 역할 C절, 지문 조건 D절, 〈보기〉 조건 E절, 옮길 뼈대 F절, 원문 짜임 G절, 정답·경쟁 선지 분해 H절, 〈보기〉 크기 I절). ${RULESREF}을 지킨다. 주제는 다음과 같다: ${TOPIC}
지금은 지문과 문항을 쓰지 않는다. 쓰기 전에 개요만 짠다. 개요에는 다음을 모두 넣는다.
(0) 주제 후보: 개요 (1) 앞에 후보 셋을 표로 낸다. | 주제 | 실제로 다루는 교과·분야 | 중심 원리(그 분야 자료에 실제로 설명되는 것) | 설계도 F절 사슬을 이 원리로 옮길 수 있는가 |. 셋 중 하나를 고르고 이유를 적는다.
(1) 주제와 개념: 고른 주제, 설계도 F절 뼈대를 이 주제에서 무엇으로 옮기는지(개념마다 한 줄), 왜 이 주제가 F절을 만족하는지.${PAN === 'PL10' ? ' 두 칸을 더한다: "제목(○○의 원리/과정/기술 꼴)", "이 이름이 실제로 쓰이는 곳(교과·분야)".' : ''} 사슬 관계마다 "실제 원리 / 지문 가정" 표시를 단다.
(2) 기능 구성표: 쌍둥이 문단마다 | 역할 | 이 문단이 다음 문단에 넘겨주는 것 | 새 정보 수 | 선지가 쓰는 정보 | 개념 뒤 구체 사례 |. 원본 G절과 같은 표를 원본에 대해서도 한 번 적어 나란히 둔다. 설계도 D절의 '갖출 것'을 어디에 두고 '말하면 안 될 것'을 어떻게 피하는지도 적는다.
(3) 〈보기〉 계획: 설계도 E·I절대로(줄 것 / 주지 말 것, 크기).
(5) 정답 설계: 설계도 H절의 역할 문장·거짓 자리·미끼를 이 주제에서 무엇으로 옮기는지, 정답 시비 위험과 막는 문장.
(6) 경쟁 선지 설계: 설계도 H절의 경쟁 선지 역할과 실제 판단 종류를 이 주제에서 무엇으로 옮기는지, 경쟁 선지 판정이 정답 판정을 대신하지 않는 이유.
(7) 정답 선지 초안 한 문장(설계도 H절의 문법 꼴).
(8) 확인할 사실 목록: 정의식·관계마다 근거와 확실도(확실 / 대체로 / 불확실).
(9) 정답·경쟁 선지 분해표: 두 선지마다 조각 명제 · 출처(지문 몇째 문단 / 〈보기〉) · 참/거짓 · 역할 문장 · 거짓 자리 · 그 거짓을 지우는 데 필요한 것(지문만 / 〈보기〉만 / 둘 다) · 실제 판단 종류. 설계도 H절과 나란히 적고 같은지 한 줄로 밝힌다.
(10) 나머지 세 선지: 각각 쓰는 〈보기〉 정보와 지문 문장 한 줄, 〈보기〉 없이 지문만으로 풀리지 않는 이유 한 줄, 묻는 판단 한 줄. 다섯 선지가 묻는 판단이 서로 겹치지 않음을 표로 보인다.
${OUTLINE_E}
(12) 내려놓은 조건: [조건 우선순위]에서 5번(원본 문단과의 대응)만 내려놓을 수 있다. 무엇을 왜 내려놓았는지 적는다.
(13) 새 주제의 말로 옮긴 비교 축: 설계도 H절의 비교 축을 이 주제에 맞게 한 줄씩 적는다.
출력 형식: '## 개요' 아래 (0)~(13) 절. 절 머리는 '### (0) …' ~ '### (13) …' 꼴로 쓴다.
${FACT}
[조건 우선순위] ${PRIORITY}
[원본 문항] ${ORIG} [설계도] ${BP} [규칙] ${RULES}${CH_MAT} [표현 규칙] ${E}`;
} else if (STEP === 'r') { out = `outline-review${TR}.md`; need = '## 결론'; inputs = [PAN + `/outline${TR}.md ## 개요`, 'BP.md B·C·D·F·G·H·I절', 'ORIG.txt']; const OL = sect(RD(`outline${TR}.md`), '## 개요');
  prompt = `너는 수능 국어 독서 영역(${FIELD}) 문항 검토자다. 아래 [개요]는 다른 출제자가 지문을 쓰기 전에 짠 개요다. 개요를 고치지 말고 판정과 제안만 적는다. 질문마다 '통과 / 고칠 것 / 판단 못 함'과 이유 두세 줄, 고칠 것이면 제안 하나.
Q1 뼈대: 개요가 설계도 F절 뼈대를 이 주제에서 빠짐없이 옮겼는가? 지문이 학생이 이어야 할 고리를 한 문장으로 이미 이어 주지 않는가?
Q2 정답 거짓 자리: 정답의 거짓이 설계도 H절의 거짓 자리와 같고, 지우는 데 필요한 것이 H절과 같은가? 그보다 쉬운 길(〈보기〉 겉모양만, 지문 한 문장만)로 지워지지 않는가?
Q3 미끼: 설계도 H절의 미끼가 이 개요에서 실제로 작동하는가?
Q4 경쟁 선지: 설계도 H절의 실제 판단 종류와 같은 판단을 요구하는가? 경쟁 선지 판정만으로 정답 정오가 드러나지 않는가?
Q5 사실: 정의식·관계가 실제 과학과 맞는가? 맞음 / 과장·단순화 / 틀림 / 확인 못 함. 네가 확실히 아는 것만 '맞음/틀림'.
Q6 짜임: 원본 G절과 맞는가? 나열로 읽힐 문단이 있는가? 기능 구성표대로라면 정보가 한 문단에 몰리지 않는가? 앞 문단이 뒤 문단의 핵심 개념을 이해하는 데 실제로 쓰이는가?
Q7 나머지 셋: 각 선지가 〈보기〉 정보와 지문 문장을 실제로 써야 판정되는가? 〈보기〉 없이 지문만으로 풀리는 선지가 둘 이상인가? 다섯 선지 가운데 같은 판단을 묻는 둘이 있는가?
Q8 분해표: 개요 (9)의 역할 문장·거짓 자리·실제 판단 종류가 설계도 H절과 같은가?
Q9 소재: (가) 중심 개념과 사슬 관계가 실제 분야에서 설명되는 것인가? 지문 가정으로만 세운 관계가 있는가? (나) 평가원이 이 주제로 독서 지문을 낼 만한가? [기출 과학 지문 제목]과 견주어 본다. (다) 내려놓은 조건이 5번뿐인가([조건 우선순위])? 하나라도 아니면 결론을 '주제를 바꿔야 함'으로 한다.
출력 형식: 맨 위 '## 결론'(그대로 써도 됨 / 고친 뒤 써야 함 / 주제를 바꿔야 함), 이어서 '## Q1'~'## Q9'.
[기출 과학 지문 제목] ${TITLES}
[조건 우선순위] ${PRIORITY}
[개요] ${OL} [설계도] ${bpSecs('BCDFGHI')} [원본 문항] ${ORIG}`;
} else if (STEP === 'o2') { out = 'outline2.md'; need = '## 개요'; inputs = BASEIN.concat(['../E.txt', PAN + `/outline${TR}.md ## 개요`, PAN + `/outline-review${TR}.md`, '../banned-topics.md 의 판 목록(주제 이름만)']); const OL = sect(RD(`outline${TR}.md`), '## 개요'), RV = RD(`outline-review${TR}.md`);
  prompt = `너는 수능 국어 독서 영역 출제자다. [개요]는 네가 짠 개요이고, [검토]는 다른 검토자의 판정이다. 검토의 '고칠 것'마다 고치고, 고치지 않는 것은 이유를 적는다. 결론이 '주제를 바꿔야 함'이면 ${TOPIC} 범위 안에서 제도를 바꿔도 되지만, 정답·경쟁 선지의 역할과 거짓 자리는 바꾸지 않고 개요 (0)~(13)을 모두 다시 쓴다. 개요만 낸다.
${LOCK} ${FACT}
출력 형식: '## 검토 대응'(Q1~Q9 한 줄씩), '## 개요'((0)~(13), 절 머리는 '### (0) …' ~ '### (13) …' 꼴). (2) 기능 구성표(쌍둥이·원본 나란히), (11) 용어표, (12) 내려놓은 조건, (13) 새 주제의 말로 옮긴 비교 축을 빠뜨리지 않는다.
[조건 우선순위] ${PRIORITY}
[원본 문항] ${ORIG} [설계도] ${BP} [규칙] ${RULES}${CH_MAT} [개요] ${OL} [검토] ${RV} [표현 규칙] ${E}`;
} else if (STEP === 'w') { out = `draft${WR}.md`; need = '## 지문'; inputs = BASEIN.concat(['../E.txt', PAN + '/outline2.md 의 마지막 ## 개요', STYLEF], WR ? [PAN + '/rewrite-input.txt (지난 판 초고·다듬은 판 점검의 실패 항목 줄)'] : []); const OL = sect(RD('outline2.md'), '## 개요');
  prompt = `너는 수능 국어 독서 영역(${FIELD}) 출제자다. [개요]대로 지문 한 편과 〈보기〉 문항 하나를 쓴다. 개요에 없는 개념·사실은 더하지 않는다. 지문 길이는 원본의 0.9~1.1배(공백 뺀 글자 수), 문단 수와 문단마다의 역할은 개요 (2) 기능 구성표대로. 설계도 D절의 '갖출 것'을 갖추고 '말하면 안 될 것'을 쓰지 않는다. 〈보기〉는 설계도 E·I절대로 쓰고, 표가 있으면 마크다운 표로. 발문은 원본 문항과 같은 꼴. 정답 선지는 개요 (7)의 문법 꼴과 (9)의 조각을 지킨다. 나머지 네 선지는 판단 하나씩, 단순하게, 서로 다른 판단. ${WRITE_E} ${EVENTS}${CHAINON ? ' ' + CHAINW : ''}${WR ? ' ' + REDO : ''} ${SAY}
${FIX}
${LOCK} ${FACT}
출력 형식: '## 지문'(문단 사이 빈 줄 하나), '## 문항'(발문, 〈보기〉, ①~⑤), '## 정답'(번호 하나), '## 경쟁 선지'(번호와 두 줄), '## 분해표'
[원본 문항] ${ORIG} [설계도] ${BP} [규칙] ${RULES}${CH_MAT} [개요] ${OL} [표현 규칙] ${E} [문체 견본] ${STYLE}${WR ? ' [지난 판 점검 결과] ' + RD('rewrite-input.txt') : ''}`;
} else if (STEP === 'f' || STEP === 'g') {
  const src = STEP === 'f' ? `draft${WR}` : process.env.CAND; if (!src) throw new Error('CAND 없음');
  const suf = src.startsWith('draft') ? WR : '-final' + WR;
  out = STEP === 'f' ? `final${WR}.md` : `ground${WR}.md`; need = '## 지문';
  const marks = RD(`marks${suf}.txt`);
  inputs = ['../RULES.txt', '../E.txt', PAN + `/${src}.md ## 지문·## 문항·## 분해표`, PAN + `/check${suf}.md`, PAN + `/struct-check${suf}.md`, PAN + `/marks${suf}.txt (코드 점검 표시·정답 깊이 신호)`, PAN + '/BP.md G·H절', PAN + '/outline2.md 의 마지막 ## 개요', PAN + '/ORIG.txt', STYLEF].concat(STEP === 'g' ? [PAN + `/answer-ground${WR}.md`, PAN + `/solve-${src}.md (마지막 풀이)`] : []);
  const dr = RD(src + '.md');
  const g = h => { const m = dr.match(new RegExp(h + '\\s*\\n([\\s\\S]*?)(?=\\n## |$)')); if (!m) throw new Error(h + ' 없음'); return m[1].trim(); };
  prompt = `너는 수능 국어 독서 영역 출제자다. [지문]과 [문항]은 네가 쓴 것이고, [검사]와 [구조 점검]은 다른 검사자의 결과다. 문장 표현만 고친다. 제도·사실·칸 구성·정답 번호·선지 역할은 바꾸지 않는다. 검사가 정답 시비나 다른 풀이 길을 지적했으면 그것을 막는 표현을 고르고, 근거를 한 문장에 몰아 쓰지 않는다. 사실이 '틀림'·'과장'이면 범위를 좁히거나 뺀다. 구조 점검에서 실패한 항목은 역할 문장·거짓 자리를 바꾸지 않는 범위에서 근거 배치·표현으로 고친다. 고칠 것이 없으면 그대로 낸다. ${SAY}
${FIX}
${STEP === 'g' ? " [정답 근거 재확인]은 다른 검사자가 정답의 근거를 인용해 보인 것이고, [마지막 풀이]에서는 정답이 서지 않은 풀이가 있었다. 정답·근거 문장을 분명히 한다." : ''} ${WRITE_E}
${LOCK}
출력 형식: '## 바꾼 곳'(바꾼 문장 전후, 이유 한 줄), '## 지문', '## 문항', '## 정답', '## 경쟁 선지', '## 분해표'
[규칙] ${RULES} [지문] ${g('## 지문')} [문항] ${g('## 문항')} [분해표] ${g('## 분해표')} [검사] ${RD(`check${suf}.md`)} [구조 점검] ${RD(`struct-check${suf}.md`)}${STEP === 'g' ? ' [정답 근거 재확인] ' + RD(`answer-ground${WR}.md`) + ' [마지막 풀이] ' + RD(`solve-${src}.md`) : ''} [표현 규칙] ${E}
[초고 점검 표시] ${marks}. 길이·문단은 개요 (2) 기능 구성표에 맞춰 고친다. E-13 표시가 있으면 낱말만 바꾸지 말고, 〈보기〉 표가 알려 줄 사실과 학생이 지문에서 추론할 사실을 다시 나눈다. 정답이 얕아졌다는 표시가 있으면 개요 (13)의 비교 축이 정답 판정에 필요하도록 정답 선지와 관련 문장을 고친다. 정답·경쟁 선지 번호와 정오는 바꾸지 않는다. [설계도 G절·H절] ${bpSecs('GH')} [개요] ${sect(RD('outline2.md'), '## 개요')} [원본] ${ORIG} [문체 견본] ${STYLE}`;
} else throw new Error('STEP 오류');
const TAG = BPSTEP ? '' : ['o', 'r', 'o2'].includes(STEP) ? TR : WR; const NAME = STEP + TAG;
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
if (need === 'AI') { const miss = needAI(res.output_text); if (miss.length) { fs.writeFileSync(path.join(D, NAME + '-FORMAT-FAIL.txt'), 'A~I 절 머리 없음: ' + miss.join(', ')); console.log('형식 실패: A~I 절 머리 없음 ' + miss.join(', ')); process.exit(4); }
  if (STEP === 'bp3') { const t = res.output_text; fs.writeFileSync(path.join(D, 'bp-api', 'BP-gen.md'), t.slice(t.search(/^## A\./m)).trim() + '\n'); } }
else if (STEP === 'o2' && !['(2)', '(12)', '(13)'].every(h => new RegExp('^#{2,5}.*\\' + h.slice(0, -1) + '\\)', 'm').test(res.output_text.slice(res.output_text.lastIndexOf('## 개요'))))) { fs.writeFileSync(path.join(D, NAME + '-FORMAT-FAIL.txt'), '개요 (2)·(12)·(13) 절 머리 없음'); console.log('형식 실패: 개요 (2)·(12)·(13) 절 머리 없음'); process.exit(4); }
else if (!res.output_text.includes(need)) { fs.writeFileSync(path.join(D, NAME + '-FORMAT-FAIL.txt'), `${need} 없음`); console.log(`형식 실패: ${need} 없음 → 이 판 멈춤`); process.exit(4); }
