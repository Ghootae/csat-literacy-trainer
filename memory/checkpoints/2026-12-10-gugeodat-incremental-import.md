---
date: 2026-12-10
scope: gugeodat-incremental-import
---

# 국어닷 신규 자료 추가

- `../suneung_db/output/manifest.json` 기준 기존 158세트를 보존하고 신규 354세트·1,644문항을 추가했다. 현재 512세트·2,396문항이다. 현재 사이트 목록 506건에는 기존 6건이 보이지 않는다.
- 신규 이미지 161개를 우선 저장했고, 2026-12-11 표본 대조에서 추가 누락 158개를 발견해 신규 이미지 총 319개를 `../suneung_db/output/assets/`에 저장했다. 새 지문 밑줄 1,221곳의 문단 내 범위와 기호를 보정했다. `[A]`류 문단 표시 99곳도 보정했다.
- `../suneung_db/scripts/validate_gugeodat.py`로 512세트 전부 검사해 실패 0건이었다. 별도 생성본과 교체 파일 708개의 해시가 일치하고 기존 158세트의 manifest 기록은 백업본과 일치한다.
- 교체 전 백업은 `tmp/gugeodat-pre-repair-2026-12-10.tar.gz`에 있다. 이 경로는 Git 관리 대상이 아니다.
- 신규 문항의 메가스터디 선택률·회차 대응은 확인하지 않았다. 기존 752문항에 대한 확인 결과를 신규 문항으로 확장하지 않는다.
- 표본 5세트의 원문 화면 대조와 전체 신규 세트의 이미지 URL·문단 표시 대조 결과는 `docs/reports/REPORT-gugeodat-five-visual-human.md`와 `REPORT-gugeodat-five-visual-desktop.md`에 기록했다.
