---
date: 2026-12-11
scope: gugeodat-paragraph-boundaries
---

# 표시 구간의 여러 문단 경계 복구

- 국어닷 원자료 512세트를 조사해 표시 구간에 여러 문단이 있는 26세트를 찾았다. 기존 5세트는 경계가 유지됐고 신규 21세트는 합쳐져 있어 원문 경계에 따라 수정했다.
- 수정 후 `../suneung_db/scripts/validate_gugeodat.py` 검사 512세트 실패 0. 원본 백업 `tmp/gugeodat-multiblock-review/before-paragraph-repair.tar.gz`, 원문 비교 및 변경 세트는 `docs/reports/REPORT-gugeodat-paragraph-block-desktop.md`.
- BB84 자료의 표시 구간에는 표가 있다. 이번 문단 경계 복구는 표 구조의 충실성을 검증하지 않았다. 수식 표현도 별도 확인이 필요하다.
