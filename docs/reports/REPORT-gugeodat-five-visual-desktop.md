# Gugeodat five set visual audit

## Scope and sources

- Source pages are public preview dialogs at `https://gugeodat.com/products/{set_id}`. Local source snapshots are `/private/tmp/gugeodat-new-cache/details/{set_id}.html`.
- Output is `/Users/mac/Projects/suneung_db/output/passages/{set_id}.json`, `questions/{set_id}.json`, and `assets/{set_id}/`.
- Reviewed set IDs were `6affa9211987726720cd9185`, `6a9f850038195cbe685e0dc0`, `6a9f67cd38195cbe685cfef2`, `6a9f678b38195cbe685cfdb3`, and `6ab0d8a0e44d416686beafca`.

## Measurements

| Set | Source issue found in initial JSON | Result after repair |
|---|---|---|
| Joseon Buddhist debate | `[A]` paragraph block missing | Block range recorded |
| ARQ and sliding window | One standalone supplement image missing | Image stored and referenced |
| Ultraviolet and infrared flame detector | No mismatch in checked structures | Same image URLs retained |
| Definition and criticism of art | No mismatch in checked structures | Section labels and image retained |
| Consumer involvement and FCB Grid | `[A]` block and one standalone supplement image missing | Both recorded |

- Before repair, a full comparison across 354 new sets found 158 source image URLs missing from 127 sets and 99 paragraph block labels in 96 sets without corresponding JSON annotations.
- After repair, the new records contain 319 distinct per-set images and 1,407 annotations. Source image URL and paragraph block label comparisons found zero missing values. The repaired 708 JSON files match the staged files byte for byte.
- `python3 /Users/mac/Projects/suneung_db/scripts/validate_gugeodat.py --output /Users/mac/Projects/suneung_db/output` checked 512 sets with zero failures.

## Interpretation and limits

The initial pair validator established internal JSON and asset consistency but did not establish completeness against source HTML. The five-set visual sample exposed two parser cases that were then checked and repaired across all new sets. A character-by-character visual review of all 354 sets remains unperformed. App rendering of paragraph block annotations is also untested.

## Safety and paths

The pre-second-repair backup is `tmp/gugeodat-pre-second-repair-2026-12-11.tar.gz`, ignored by Git. The earlier backup is `tmp/gugeodat-pre-repair-2026-12-10.tar.gz`. Both were created before replacement. Existing 158 manifest records remained unchanged.
