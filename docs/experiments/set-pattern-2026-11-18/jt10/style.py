# jt10 말투 검사(codex, 새 세션). 두 글(지문+〈보기〉)을 섞어 X/Y 로 주고 기출 지문 견본과 대어 본다. 사용: python3 style.py <판> <새 문서> <다른 문서 | orig>. 섞은 순서는 KEY-style.md 에만.
import sys, os, re, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from common import *
PAN, A, B = sys.argv[1:4]; D = os.path.join(HERE, PAN)
def text(doc):
    if doc == 'orig': p, q = orig_parts(open(os.path.join(D, 'ORIG.txt'), encoding='utf8').read())
    else:
        s = open(os.path.join(D, doc), encoding='utf8').read(); p, q = sec(s, '## 지문'), sec(s, '## 문항')
    return '## 지문\n\n' + p + '\n\n## 〈보기〉\n\n' + bogi(q) + '\n'
pair = [(A, text(A)), (B, text(B))]; random.Random(f'20261205-{PAN}').shuffle(pair)
style = open(os.path.join(HERE, f"style-{ {'GS12': 'H', 'BL': 'L', 'PL10': 'S'}[PAN] }.md"), encoding='utf8').read()
HEAD = '작업 폴더의 X.md, Y.md(글 두 편: 지문과 〈보기〉)와 STYLE.md(기출 지문 견본)를 보고 아래 검사를 한다. 글을 고치지 마라. 이 폴더의 파일 말고 다른 파일은 열지 말고 인터넷·API도 쓰지 마라. 쉬운 말로 한국어로 써라.\n\n'
P = HEAD + '두 글(X, Y)과 기출 지문 견본이 있다. 각 글에서 기출 지문이라면 쓰지 않았을 문장을 모두 골라라. 기준: 개념어를 개념어로만 설명함, 독자에게 주의를 지시하거나 뒤의 판단을 귀띔함, 사건의 이유·결과·순서가 빠짐, 추상 명사 주어가 쌓임, 한 문장에 예외가 겹침. 문장마다 기준 하나와 이유 한 줄. 끝에 글마다 문장 수.\n맨 마지막 줄은 아래 형식 그대로 적어라(코드가 읽는다): `말투요약 X=0 ; Y=0` 꼴.\n'
a = codex(P, {'X.md': pair[0][1], 'Y.md': pair[1][1], 'STYLE.md': style}, f'jt10{PAN}style.')
m = re.findall(r'말투요약\s*X\s*=\s*(\d+)\s*;\s*Y\s*=\s*(\d+)', a); assert m, '말투 요약 줄 없음'
open(os.path.join(D, 'style-check.md'), 'w', encoding='utf8').write('# 말투 검사 (codex gpt-6.1-sol, 새 세션)\n\n' + a.strip() + '\n')
open(os.path.join(D, 'KEY-style.md'), 'w', encoding='utf8').write(f'# 말투 검사 섞은 순서 키\n\nX={pair[0][0]}\nY={pair[1][0]}\n문장 수: ' + ' ; '.join(f'{pair[i][0]}={m[-1][i]}' for i in (0, 1)) + '\n')
print(PAN, '말투 검사 끝')
