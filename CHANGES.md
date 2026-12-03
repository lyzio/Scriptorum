# Scriptorum 0.8.2 — Changes

Base: **0.8.1** (`main`, commit 89b32d0). Design document D2, section 7, section 10: Intel Macs dropped, cryptography 50.0.0, two code-scanning warnings.

No GitHub issue is fixed by this build.

## Added

| File | Why |
|---|---|
| `tests/test_0_8_2.py` | T-UI-61, T-REL-18 |

## Changed

| File | Why |
|---|---|
| `scriptorum/__init__.py`, `pyproject.toml`, `ui-src/package.json` | Version 0.8.2; cryptography 50.0.0 |
| `scriptorum/core/packs.py` | The runtime a release is made for: cryptography 50.0.0 |
| `.github/workflows/installers.yml` | No Intel Mac installer |
| `.github/workflows/audit.yml` | No advisory is ignored |
| `.github/workflows/release.yml` | cryptography 50.0.0 |
| `ui-src/inline.ts`, `scriptorum/ui/dist/app.js`, `tests/js/inline.cjs` | The inline element's name is escaped in its chip |
| `README.md`, `packaging/README.md`, `packaging/docs/BUILD-MACOS.md`, `packaging/docs/RELEASE.md`, `packaging/user-docs/INSTALL-macOS.txt` | Apple silicon only |
| `tests/test_m6d.py` | T-REL-09 no longer expects the Intel machine |
| `CHANGELOG.md`, `TEST-REPORT.md`, `CHANGES.md` | This build |

## Deleted

None.
