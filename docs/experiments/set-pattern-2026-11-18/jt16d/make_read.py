# jt16d: 사람 읽기 묶음 READ-jt16d-ghootae.md 와 보고서용 판별 표(table.md)를 만든다. 사용(저장소 루트): python3 docs/experiments/set-pattern-2026-11-18/jt16d/make_read.py
import os, re, json
SP = 'docs/experiments/set-pattern-2026-11-18'; OUT = f'{SP}/jt16d'
PANS = [('GM7-v1c', 'jt14', '경마'), ('PL10-v2', 'jt13', '플라스틱'), ('GS12-v2', 'jt13', '물·실'), ('BL-v1', 'jt13', '중복보험')]
rd = lambda p: open(p, encoding='utf8').read()
def sec(src, h):
    ms = list(re.finditer(r'(?m)^[ \t]*' + re.escape(h) + r'\s*\n([\s\S]*?)(?=\n## |\Z)', src)); return ms[-1].group(1).strip() if ms else ''
def sents(t): return [x for x in re.split(r'(?<=[.?!다])\s+|\n', t) if x.strip()]
def bold(new, old):
    """old 에 없는 문장을 굵게."""
    os_ = set(s.strip() for s in sents(old)); out = []
    for line in new.split('\n'):
        parts = re.split(r'(?<=[.?!])\s+', line); nl = []
        for p in parts:
            s = p.strip()
            nl.append(f'**{s}**' if s and s not in os_ and not s.startswith(('|---', '**〈보기〉**')) and not re.fullmatch(r'[|\s:-]+', s) else p)
        out.append(' '.join(nl))
    return '\n'.join(out)
def explain(doc):
    h = sec(doc, '## 해설'); return h if h else ('정답: ' + sec(doc, '## 정답') + '\n\n경쟁 선지: ' + sec(doc, '## 경쟁 선지'))
L = ['# jt16d 사람 읽기 묶음 — 원본 → 고치기 전 → 최종 (2026-12-09)', '', '굵은 글씨 = 고치기 전 판에 없던 문장(새로 쓰거나 바뀐 문장). 정답·경쟁 선지·해설은 각 문항 바로 밑.', '']
T = ['| 판 | 고칠 곳 처음 → 1회 뒤 → 2회 뒤 | 회차별 가르기(미끼/정답·경쟁/다른 선지/표현) | 즉석 재생성 | 설계도 통과 | QJ(해결/일부/안 됨/나빠짐) | 블라인드 | 판 통과 | 최종 | 비용 |', '|---|---|---|---|---|---|---|---|---|---|']
for pan, jt, ko in PANS:
    P = f'{OUT}/{pan}'
    if not os.path.exists(f'{P}/result.json'): L += [f'## {ko} ({pan})', '', '(결과 없음 — 멈춘 판. path.txt·STOP.txt 참고)', '']; T.append(f'| {ko} | 결과 없음 | | | | | | | | |'); continue
    r = json.load(open(f'{P}/result.json', encoding='utf8')); ri = r.get('rinfo', [])
    T.append(f'| {ko} ({pan}) | {" → ".join(map(str, r.get("counts", [])))} | ' + ' ; '.join(f'{i["round"]}회 ' + '/'.join(str(i.get("triage", {}).get(k, 0)) for k in ("decoy", "design", "other", "expr")) for i in ri)
             + ' | ' + ' ; '.join(f'{i["round"]}회 ' + (', '.join(f'{k} {v}' for k, v in i.get('quick', {}).items()) or '-') for i in ri) + ' | ' + ' ; '.join(f'{i["round"]}회 {i.get("bp")}' for i in ri)
             + ' | ' + ' ; '.join(str(i.get('judge')) for i in ri if 'after' in i) + ' | ' + ' ; '.join(str(i.get('blind')) for i in ri if 'blind' in i)
             + f' | {"통과" if r.get("pass_ok") else ("불통과: " + ", ".join(k for k, v in r.get("pass_detail", {}).items() if not v) if "pass_detail" in r else "-")} | {r.get("final_source")} | ${r.get("cost")} |')
    n = r.get('rounds', 0); last = rd(f'{P}/doc{n}.md') if n and os.path.exists(f'{P}/doc{n}.md') else None; in0 = rd(f'{P}/in0.md')
    if not last: L += [f'## {ko} ({pan})', '', (f'고친 판 없음 — {r["rinfo"][-1].get("note", "")}. 최종 = 입력 판(jt16c 입력과 같음).' if r.get('rinfo') else f'고칠 곳 0 — {r.get("status")}'), '']; continue
    orig = rd(f'{SP}/{jt}/{pan.split("-")[0]}/orig-sheet.md')
    L += [f'## {ko} ({pan})', '', f'최종: {r.get("final_source")} (판 통과 {"통과" if r.get("pass_ok") else "불통과"}) — 아래 "최종"은 마지막으로 고친 판(doc{n})이다.', '',
          '### 원본(기출)', '', sec(orig, '## 지문'), '', sec(orig, '## 문항'), '',
          '### 고치기 전', '', sec(in0, '## 지문'), '', sec(in0, '## 문항'), '', '#### 정답·경쟁 선지·해설(고치기 전)', '', explain(in0), '',
          f'### 최종(doc{n})', '', bold(sec(last, '## 지문'), sec(in0, '## 지문')), '', bold(sec(last, '## 문항'), sec(in0, '## 문항')), '', f'#### 정답·경쟁 선지·해설(doc{n})', '', explain(last), '']
open(f'{SP}/READ-jt16d-ghootae.md', 'w', encoding='utf8').write('\n'.join(L) + '\n'); open(f'{OUT}/table.md', 'w', encoding='utf8').write('\n'.join(T) + '\n'); print('\n'.join(T))
