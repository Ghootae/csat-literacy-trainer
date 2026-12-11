// jt23d 가짜 호출(L12; r2 고친 판은 점수 낮게 → 되돌림 길 시험)
// jt23c 가짜 호출(바퀴 점수: r1은 낮게, r2부터 높게)
// jt23b 가짜 호출(jt23 사본 + 엄한 판단자 형식)(MOCK=1): API 없이 흐름만 시험한다. 이름에 따라 그럴듯한 형식의 답을 돌려준다.
export default function mock(name, prompt) {
  if (name.startsWith('base')) return '## 기준선\n### B1\n- 위치: "가"\n- 종류: 밀도\n- 내용: 예\n- 정도: 보통\n## 기준선 개수: 1\n';
  if (name.includes('-crit')) return '## 작업 1 대응표\n...\n## 걸린 곳\n### C1\n- 위치: "기름의 5분의 4"\n- 문제: 목적 없는 장면\n- 원본은: "0.9 이상의 전환율"\n- 왜 문제: 멈춤\n- 심각도: 핵심\n- 출처: 비판\n- 고칠 방향: 방식의 성질로\n## 독자 지적 처리\n없음\n## 탈락 사유\n1. a\n## 핵심 개수: 1\n';
  if (name.includes('-rev')) {
    const b = prompt.split('[쌍둥이 판]\n')[1].split('\n[원본 시험지]')[0];
    return '## 받아들임/반박\n- C1: 받아들임 | 의도: 값 | 수단: 성질\n## 잠금 확인\n- 정답 번호: 4\n## 설계로\n없음\n## 고친 판\n' + b.replace('## 지문\n', '## 지문\n(고침 ' + name + ') ') + '\n## 바뀐 곳\n- 전: a → 후: b\n';
  }
  if (name.includes('-match')) return '- K1: 잡음 큼 — W1\n- K2: 잡음 작음 — W2\n- K3: 못 잡음 — 없음\n- K4: 잡음 모름 — W3\n';
  if (name.includes('judge')) {
    const ok = name.startsWith('orig') || name.includes('-orig-') || /^r[2-6]/.test(name);
    const bad = name.startsWith('r1') && name.includes('-b');
    return `## 문단 요약\n...\n## 풀이\n① 부적절 — x\n답: ${bad ? '⑤' : (name.startsWith('H16') ? '①' : '④')}\n답 후보: 하나\n## 결론\n큰 곳 개수: ${ok ? 0 : 1}\n판정: ${ok ? 'OK' : '아님'}\n점수: ${ok ? 4 : 2}/5\n이유:\n1. "기름" — 왜 덜어내나\n`;
  }
  if (/^r\d-score/.test(name)) { const parts = prompt.split(/\n\[판 V\d+\]\n/).slice(1); return parts.map((t, i) => { const lo = t.includes('(고침 r2-rev)'); return `## V${i + 1}\n지문: ${lo ? 5 : 8}/10\n문항: ${lo ? 5 : 8}/10\n흠: "y${i}" — z`; }).join('\n'); }
  if (name.startsWith('score')) { const n = (prompt.match(/\[판 V\d+\]/g) || []).length; return Array.from({ length: n }, (_, i) => `## V${i + 1}\n지문: ${5 + (i % 3)}/10\n문항: 6/10\n흠: "x" — y`).join('\n'); }
  return '?';
}
