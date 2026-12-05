# V4(기준 절차) 원문에서 프롬프트에 넣을 단락을 글자 그대로 떼어 V4-*.txt 로 저장한다. --check 는 저장된 파일이 V4 의 부분 문자열인지 확인만 한다.
import os, sys
H = os.path.dirname(os.path.abspath(__file__))
V4 = open(os.path.join(H, '../../../handoffs/strategy/twin-gen/PROCEDURE-twin-v4.md'), encoding='utf8').read()
def cut(start, end, incl=True):
    a = V4.index(start); b = V4.index(end, a); return V4[a:b + len(end) if incl else b].rstrip('\n')
def line(start): return cut(start, '\n', False)
parts = {
    'V4-F.txt': cut('**설계도 F절은 두 부분으로 쓴다 [v4]**', '\n- 이 꼴은 jt9', False) + '\n' + line('- **더 적지 않는 것:**'),
    'V4-T1.txt': cut('**T-1 소재 규칙 고침', '\n- **법 주제 [v4]', False) + '\n' + line('- **수능 지문감 (2026-12-05'),
    'V4-LAW.txt': line('- **법 주제 [v4]'),
    'V4-PRIORITY.txt': cut('**조건 우선순위와 내려놓기', '- 개요 검토가 내려놓은 조건이 5번뿐인지 확인한다.'),
    'V4-TABLE.txt': cut('### 개요 검토 결론 [v4]', '| 고칠 것 없음 | 그대로 | 6 쓰기 |'),
    'V4-SCOPE.txt': cut('**2번(문항 짜임)이 보는 범위는 v2 그대로다:**', "(설계도 F절 '나머지 셋은 고정하지 않음')."),
    'V4-8B.txt': cut('"너는 수능 국어 독서 영역 출제자다.', '(가)~(마) 중 어느 것인지)."')[1:-1],
}
for n, t in parts.items():
    p = os.path.join(H, n)
    if '--check' in sys.argv:
        s = open(p, encoding='utf8').read().rstrip('\n')
        ok = s == t and all(l in V4 for l in s.split('\n')); print(n, len(s), '같음' if ok else '다름'); assert ok, n
    else: open(p, 'w', encoding='utf8').write(t + '\n'); print(n, len(t))
