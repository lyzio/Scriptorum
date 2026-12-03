# Scriptorum 0.8.2 — Test Report

| | |
|---|---|
| Version | 0.8.2, on `build/0.8.2` |
| Platform | Linux (x86-64), headless, in the build session; GitHub Actions for the pushed commit |
| Pinned versions | PySide6 6.8.3 · typst 0.15.0 · spylls 0.1.7 · cryptography 50.0.0 · keyring 25.7.0 · pypdf 7.2.0 · truststore 0.10.4 |
| Date | 3 December 2026 |
| Result | **512 passed**, 0 failed, 1 skipped (T-DOC-05, which needs Zensical): GitHub's Tests run 47161017123 for commit 1514e38 |

## Results

| ID | Result | Notes |
|---|---|---|
| Every test of M1 to 0.8.1 | Pass | GitHub's full run |
| T-UI-61 | Pass | New, `tests/test_0_8_2.py`: the name of an inline element is escaped |
| T-REL-18 | Pass | New: cryptography 50.0.0 everywhere, no ignored advisory |
| T-REL-09 | Pass | Corrected: no Intel Mac in the installers job |
| Dependency audit | Pass | pip-audit 2.10.1 on the seven pins, nothing ignored: no known vulnerabilities |
| T-BUILD-03 | Pass here | m1-basic: `8d2c3db82974b610e7a745d1b21bc6ed2cf4fac4e32d379bb28c7c351f7c8d69`, unchanged |
| T-USE | Not run | Nothing the author sees changes |
| Installers with cryptography 50.0.0 (T-BUILD-35, T-REL-17) | Pending | Run the Installers workflow on `build/0.8.2` |
| T-REL-01, T-REL-10 | Pending | Install on a real Mac with Apple silicon |
| Code-scanning warnings closed | Pending | Check GitHub's Security tab after the merge |

## Found while building

Nothing.
