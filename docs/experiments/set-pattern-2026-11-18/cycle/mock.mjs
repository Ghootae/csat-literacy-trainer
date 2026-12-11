// 싸이클 v1 가짜 호출(MOCK=1). 정답 = MOCK_KEY. 판단자 점수를 바퀴마다 정해 네 길을 다 지나게 한다.
//   t0 2점(아님) → r1 1점(아님, 평균 낮음 → 되돌림) → r2 3점(아님, 평균 높음 → 이어 고침)
//   → r3 OK 4점, 점수 낮음 → 되돌림(점수) → r4 OK 4점, 점수 높음 → 멈춤.
const C = '①②③④⑤';
export default function mock(name, prompt) {
  const key = C[(+process.env.MOCK_KEY || 1) - 1];
  if (name.startsWith('base')) return '## 기준선\n### B1\n- 위치: "가"\n- 종류: 밀도\n- 내용: 예\n- 정도: 보통\n## 기준선 개수: 1\n';
  if (name.includes('-crit')) return '## 작업 1 대응표\n...\n## 걸린 곳\n### C1\n- 위치: "가"\n- 문제: 목적 없는 장면\n- 원본은: "나"\n- 왜 문제: 멈춤\n- 심각도: 핵심\n- 출처: 비판\n- 고칠 방향: 성질로\n## 독자 지적 처리\n없음\n## 탈락 사유\n1. a\n## 핵심 개수: 1\n';
  if (name.includes('-rev')) {
    const b = prompt.split('[쌍둥이 판]\n')[1].split('\n[원본 시험지]')[0];
    return '## 받아들임/반박\n- C1: 받아들임 | 의도: 값 | 수단: 성질\n## 고친 판\n' + b.replace('## 지문\n', '## 지문\n(고침 ' + name + ') ') + '\n## 바뀐 곳\n- 전: a → 후: b\n';
  }
  if (name.includes('judge')) {
    const r = (name.match(/^r(\d)/) || [])[1];
    const [ok, sc] = name.startsWith('orig') ? [1, 5] : r === '1' ? [0, 1] : r === '2' ? [0, 3] : r ? [1, 4] : [0, 2];
    return `## 풀이\n① x\n답: ${key}\n답 후보: 하나\n## 결론\n큰 곳 개수: ${ok ? 0 : 1}\n판정: ${ok ? 'OK' : '아님'}\n점수: ${sc}/5\n이유:\n1. "가" — 왜\n`;
  }
  if (/^r\d-score/.test(name)) { const parts = prompt.split(/\n\[판 V\d+\]\n/).slice(1); const r = name[1]; return parts.map((t, i) => { const isNew = t.includes(`(고침 r${r}-rev)`); const v = isNew ? (r === '3' ? 5 : 9) : 7; return `## V${i + 1}\n지문: ${v}/10\n문항: ${v}/10\n흠: "y" — z`; }).join('\n'); }
  if (name.startsWith('score')) { const n = (prompt.match(/\[판 V\d+\]/g) || []).length; return Array.from({ length: n }, (_, i) => `## V${i + 1}\n지문: 6/10\n문항: 6/10\n흠: "x" — y`).join('\n'); }
  return '?';
}
