# jt10 0·1단계(0원): 문체 견본, 판별 재료 복사, 금지 목록, 조건 우선순위·기출 과학 지문 제목. 사용(저장소 루트): python3 docs/experiments/set-pattern-2026-11-18/jt10/prep.py
import os, re, shutil
SP = 'docs/experiments/set-pattern-2026-11-18'; J9 = SP + '/jt9'; O = SP + '/jt10'; TG = 'docs/handoffs/strategy/twin-gen'
def rd(p): return open(p, encoding='utf8').read()
def wr(p, t): open(p, 'w', encoding='utf8').write(t)
STYLE = {'H': [('Q30', '플로리디'), ('Q18', '하먼')], 'L': [('Q28', '데이터 이동권'), ('Q39', '허가(산림 건축)')], 'S': [('Q20', '열팽창'), ('Q17', '이차 전지')]}
key = rd(SP + '/hb11/KEY.md'); src_note = ['# 문체 견본 출처 (hb11/KEY.md 에서 이름으로 찾음, ## 지문 부분만)\n']
for k, lst in STYLE.items():
    out = []
    for i, (q, name) in enumerate(lst, 1):
        row = [l for l in key.split('\n') if l.startswith(f'| {q} |')][0]; assert '기출' in row
        t = rd(f'{SP}/hb11/{q}/CHECK.md'); a = t.index('\n## 지문'); b = t.index('\n## 문항')
        psg = re.sub(r'^\s*## 지문\s*', '', t[a:b]).strip(); psg = re.sub(r'^\[\d+문단\]\s*', '', psg, flags=re.M)
        assert '①' not in psg.split('\n')[-1] and len(psg) > 700
        out.append(f'[기출 지문 견본 {i}]\n\n{psg}'); src_note.append(f'- style-{k} 견본 {i}: {SP}/hb11/{q}/CHECK.md ({name}) · KEY 행 {row}')
    wr(f'{O}/style-{k}.md', '\n\n'.join(out) + '\n')
wr(f'{O}/style-sources.md', '\n'.join(src_note) + '\n')
for p in ['GS12', 'BL', 'PL10']:
    shutil.copy(f'{J9}/{p}/ORIG.txt', f'{O}/{p}/ORIG.txt')
for p in ['GS12', 'BL']: shutil.copy(f'{J9}/{p}/chosen.md', f'{O}/{p}/prev.md')
for f in ['BP.md', 'BPH.txt', 'orig-solve.md', 'orig-solve.json', 'orig-bogi-conflict.md', 'R-orig.md']: shutil.copy(f'{J9}/PL10/{f}', f'{O}/PL10/{"BPH-orig.txt" if f == "BPH.txt" else f}')
shutil.copy(f'{J9}/PL10/BP.md', f'{O}/PL10/bp-api/BP-gen.md')
b = rd(J9 + '/banned-topics.md').rstrip('\n'); wr(O + '/banned-topics.md', b.replace('# jt9 금지', '# jt10 금지').replace('세 판 공통.', 'jt9 목록 + jt9 PL10 주제.') + '\n- 환기구 덮개용 금속 타공판\n')
pr = rd(TG + '/PROCEDURE-twin-v2.md'); a = pr.index('**조건 우선순위와 내려놓기'); z = pr.index('- 근거:', a)
block = pr[a:z].strip(); block = block.replace(' (2026-12-05 Ghootae "오케이")', ''); wr(O + '/PRIORITY.txt', block + '\n')
ck = rd(TG + '/jt7/CHECK-topic-naming-gichul.md'); a = ck.index('## 결과'); lines = [l for l in ck[a:].split('\n') if re.match(r'^- (현상·원리|장치·기술|생명 과정|방법·공정):', l)]; assert len(lines) == 4
wr(O + '/TITLES.txt', '\n'.join(lines) + '\n')
for k in 'HLS': print(k, len(re.sub(r'\s', '', rd(f'{O}/style-{k}.md'))))
print(block); print(rd(O + '/TITLES.txt'))
