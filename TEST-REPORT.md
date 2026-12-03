# Scriptorum 0.8.1 — Test Report

| | |
|---|---|
| Version | 0.8.1, on `build/0.8.1` |
| Platform | Linux (x86-64), headless, in the build session; GitHub Actions for the pushed commit |
| Pinned versions | PySide6 6.8.3 · typst 0.15.0 · spylls 0.1.7 · cryptography 48.0.1 · keyring 25.7.0 · pypdf 7.2.0 · truststore 0.10.4 |
| Date | 3 December 2026 |
| Result | **510 passed**, 0 failed, 1 skipped (T-DOC-05, which needs Zensical): GitHub's Tests run 47150399229 for commit e8e1f70 |

## Results

| ID | Result | Notes |
|---|---|---|
| Every test of M1 to 0.7.8 | Pass | Full run in the build session; T-UI-34 updated for the two new libraries |
| T-BUILD-35 | Pass | Also in a packaged Linux app: every kind of PDF was written |
| T-BUILD-36, 37, T-UI-60, T-REL-16, T-LOOK-16 | Pass | New, `tests/test_0_8.py` |
| T-REL-17 | Pass on Linux | The packaged app got the update file; macOS and Windows run it in the installers job |
| T-BUILD-03 | Pass here | m1-basic: `8d2c3db82974b610e7a745d1b21bc6ed2cf4fac4e32d379bb28c7c351f7c8d69`, unchanged |
| T-USE-01, T-USE-02 | Pass | One friction, below |
| T-REL-01, T-REL-10 | Pending | Install on a real Mac and export; check for updates |
| T-REL-02, T-DOC-06, T-EXT-16, T-LOOK-07 | Pending | As in 0.7.8 |

## Found while building

- Without the second skull, the WH40KRP page band touched the act heading: space added.
- WH40KRP: the stat head "MANIPULATION" is wider than its box in a column (older than this build, not fixed).

## T-USE finding

- Friction (older, M5): adding a map always goes through a file dialog.

The new test rows are in the project document `claude/Test Plan — added tests, 0.8`.
