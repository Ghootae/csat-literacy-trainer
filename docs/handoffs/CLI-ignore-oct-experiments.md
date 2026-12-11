# CLI-ignore-oct-experiments — 10월 실험 폴더·EBS PDF를 git 무시 목록에 (2026-12-11 저녁, 웹 작성)

Ghootae 결정(12-11 오후 7시): 10월 실험 폴더는 Mac에만 두고 git은 무시. EBS PDF도 넣지 않음. API 비용 없음.

```
[지시] 아직 추적되지 않은 10월 실험 폴더와 EBS PDF를 .gitignore 에 넣고 .gitignore 만 커밋·푸시한다. API 호출 없음.
git checkout / stash / restore / reset --hard / clean 금지. 파일을 지우지 않는다.

0. 브랜치 experiment/problem-solving-mvp 확인.
1. git status --porcelain -uall 로 남은 미추적 파일을 모은다. 그 파일들이 들어 있는 docs/experiments/ 바로 아래 폴더 이름을 뽑는다.
   - 그 폴더 안에 이미 추적 중인 파일(git ls-files 로 확인)이 하나라도 있으면 그 폴더는 통째로 무시하지 말고 목록만 보고한다.
   - 추적 중인 파일이 없는 폴더만 .gitignore 에 "docs/experiments/<폴더 이름>/" 한 줄씩 덧붙인다(주석 "# 10월 실험 산출물: Mac에만 보관(12-11 결정)" 아래).
2. EBS PDF: .gitignore 에 "docs/*.pdf" 를 덧붙인다(주석 "# 저작권 자료 PDF").
3. git status --porcelain 이 비었는지 본다. 남은 것이 있으면 목록 보고.
4. git add .gitignore → 커밋 "chore: 10월 실험 산출물·PDF는 Mac에만 보관(git 무시)" → git push origin experiment/problem-solving-mvp.
5. 보고: 커밋 해시, 무시한 폴더 수, 남은 미커밋 파일 수(0이어야 함).
```

## 쉬운 설명
- **무엇을:** 10월 실험 폴더(약 278MB)와 EBS PDF를 git이 앞으로 무시하게 해요. 파일은 Mac에 그대로 남아요.
- **왜:** 중간 산출물이 대부분이라 저장소만 무거워지고, PDF는 저작권 자료예요. 이걸 끝내면 미커밋 파일이 0이 돼서 다음부터 커밋 보고가 깔끔해져요.
- **참고:** 이 폴더들은 git에 없으니 Mac이 고장 나면 사라져요. 남겨 두고 싶으면 가끔 외장 디스크나 클라우드에 폴더째 복사해 두세요.
- **비용:** API 비용 없음.
