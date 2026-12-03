# Scriptorum 0.8.1 — Changes

Base: **0.7.8** (`main`, commit 370c1bc). A bug-fix release (design document F7.2, F7.5, F8, 11.5, F12, F21, section 10).

Fixes #36, #38, #39, #40, and two faults without an issue yet: export wrote no file in the installed app, and an unexpected export failure was silent.

## Added

| File | Why |
|---|---|
| `scriptorum/core/releasecheck.py` | The export check and update check a packaged app passes before release |
| `scriptorum/licences/parts/pypdf.txt`, `truststore.txt` | Licence texts of the two libraries |
| `tests/test_0_8.py` | T-BUILD-35 to 37, T-UI-60, T-REL-16, 17, T-LOOK-16 |

## Changed

| File | Why |
|---|---|
| `scriptorum/__init__.py`, `pyproject.toml`, `ui-src/package.json` | Version 0.8.1; pypdf 7.2.0 and truststore 0.10.4 are pinned dependencies |
| `scriptorum/__main__.py` | The two release-check flags |
| `scriptorum/api/build.py` | An export never fails silently; preview warnings for blocks not found on the pages (#40) |
| `scriptorum/api/net.py`, `scriptorum/core/updates.py`, `ui-src/app.ts`, `scriptorum/ui/dist/app.js` | Operating system certificates; own message for a certificate fault (#38) |
| `scriptorum/core/session.py` | Page matching that skips a block it cannot find (#40) |
| `scriptorum/core/packs.py` | pypdf and truststore are part of the runtime, so older installers are asked to install anew |
| `scriptorum/core/about.py`, `scriptorum.en` strings (about, error, update, warning) | About rows and the new messages |
| `scriptorum.core/typst/elements.typ`, every theme's `templates/creature.typ` | Information in a creature card prints (#39) |
| `scriptorum.wh40krp/templates/_style.typ` | One skull, readable scene line, space below the band (#36) |
| `packaging/common/scriptorum.spec`, `smoke_test.py`, `packaging/build.py` | pypdf and truststore ship in the app; export and update checks |
| `.github/workflows/installers.yml` | The installers job makes the real update request |
| `tests/test_m6b.py` | About window lists the two new libraries (design section 7) |
| `README.md`, `CHANGELOG.md`, `TEST-REPORT.md`, `CHANGES.md` | This build |

## Deleted

None.
