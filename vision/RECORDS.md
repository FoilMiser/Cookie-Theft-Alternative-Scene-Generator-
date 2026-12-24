# The test records

The test records are the files in the subfolders of `vision/`: each screen's key, the readers' descriptions and the
scorers' marks (`vision/v0XX/`), the isolation benches and their rounds (`vision/isolation_v0XX/`), the design tests and
their pictures (`vision/design_tests_v0XX/`), the review of v0.55's pictures (`vision/review_v055/`) and the fork tests
(`vision/fork_tests_v08/`). Up to v0.82 git kept them with everything else. From v0.83 git leaves them out
(`.gitignore`: `vision/*/`), and so does the release zip. The files directly in `vision/` (the flaw lists, the summaries
of the screens and benches, the README texts and the screen tools) stay in git.

The records are kept as zips on the repository's GitHub releases
(https://github.com/FoilMiser/Cookie-Theft-Alternative-Scene-Generator-/releases):

| GitHub release | Zip | Files | Bytes | SHA-256 | What it holds |
|---|---|---|---|---|---|
| `records-v0.82` | `tpdb_records_to_v0.82.zip` | 20,026 | 945,634,349 | `f631df3a20151f91fbd3388df87731732cae95af0449f6017f4a27c515fbcb3c` | Every subfolder of `vision/`, v0.4 to v0.82, as at commit febf5d776 |
| `records-v0.83` | `tpdb_records_v0.83.zip` | 154 | 295,405 | `fd895593e92430923fa9fb4b73e319d9388b462d672be7612a596b9691fb7ee4` | v0.83's new records: `vision/v083/`, the eightieth screen's key, descriptions, scores and gate (every earlier record file is in the zip above with the same bytes) |
| `records-v0.84` | `tpdb_records_v0.84.zip` | 140 | 281,907 | `176c51840a494c199dd2b23315aa4614251000064b58eb58ee7243eac5b21c30` | v0.84's new records: `vision/v084/`, the eighty-first screen's key, descriptions, scores and gate (every earlier record file is in the zips above with the same bytes) |
| `records-v0.85` | `tpdb_records_v0.85.zip` | 193 | 357,764 | `28001da7f564cde13d18185a9197696c4aa9a56796bdfe972ab29fb894b782a1` | v0.85's new records: `vision/v085/`, the eighty-second screen's key, descriptions, scores and gate (145 files), and `vision/v085/first_six_medium/`, the 48 descriptions that the first six readers wrote at the effort setting medium, set aside unscored (every earlier record file is in the zips above with the same bytes) |
| `records-v0.86` | `tpdb_records_v0.86.zip` | 155 | 305,524 | `287e59dd15b8e9d28814a017733ce9092329957833a64d578356af686c892ead` | v0.86's new records: `vision/v086/`, the eighty-third screen's key, descriptions, scores and gate (every earlier record file is in the zips above with the same bytes) |
| `records-v0.87` | `tpdb_records_v0.87.zip` | 141 | 285,208 | `f82b3d3762e2ca6ee1ec9f529dddc1a1316ff4459551d6099a467aaa2fb644ce` | v0.87's new records: `vision/v087/`, the eighty-fourth screen's key, descriptions, scores and gate (every earlier record file is in the zips above with the same bytes) |
| `records-v0.88` | `tpdb_records_v0.88.zip` | 263 | 4,417,055 | `f12a9b53d85b7d7e12f0f77f415b29ea1f8def0293e0dacb0bdcb80ccef35da4` | v0.88's new records: `vision/v088/`, the eighty-fifth screen's key, descriptions, scores and gate, with the first readings and the pictures as first read of the 20 pictures read again (`first/`); `vision/v188/`, v0.87's set read by v0.88's readers; `vision/v288/` and `vision/v388/`, the second and third readings (every earlier record file is in the zips above with the same bytes) |
| `records-v0.89` | `tpdb_records_v0.89.zip` | 567 | 46,050,118 | `cbaaf34046b888c4070dc3562e69c5d354e0f76f37af3a180d4e33e5fa25fcfe` | v0.89's new records: `vision/v089/`, the eighty-sixth screen's key, descriptions, scores and gate; `vision/isolation_v089/`, the three drawing tests of the branch in the tree, with their 204 pictures (half of them hold drawings that no package has), descriptions and counts (every earlier record file is in the zips above with the same bytes) |

Each release from v0.83 adds a row: `python3 package_release.py 0.XX --records` writes `tpdb_records_v0.XX.zip`, with
every record file that no earlier records zip holds with the same bytes, and it goes on a GitHub release `records-v0.XX`.

To put the records back, download the zips into the repository's root and unpack them there, oldest first. Every file
goes back to its own place under `vision/`. Keep the zips there too: `.gitignore` leaves them out, and
`package_release.py --records` reads them.

Never check out an older commit or branch in this folder and come back. Those commits track the records, so git writes
them over the ignored copies, and coming back deletes them from disk. Read an old file with `git show <commit>:<path>`,
or check the commit out in a separate `git worktree`.

The old files also stay in the repository's history, so a full clone is no smaller than before.
