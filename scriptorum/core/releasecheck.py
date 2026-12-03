"""The checks a packaged app passes before release (design document F7.5, F21;
0.8). Run by packaging/common/smoke_test.py, inside the packaged app itself, so
a library left out of the package is found before anybody installs it.

  --scriptorum-export-check <report file>   every kind of PDF export of the
                                            example adventure writes its file
  --scriptorum-update-check <report file>   one real request to the update
                                            address gets the update file (#38)

The report file holds "ok" or the reason. Neither runs in normal use, and the
update check is the only part that uses the network, through the gate.
"""

from __future__ import annotations

import os
import tempfile
import traceback
from pathlib import Path


def export_check() -> str:
    """Empty string when every variant writes its PDF, else what failed."""
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
        os.environ["SCRIPTORUM_HOME"] = str(Path(tmp) / "home")
        os.environ["SCRIPTORUM_DOCUMENTS"] = str(Path(tmp) / "documents")
        from scriptorum.core.session import Session

        session = Session.start()
        session.open(session.open_example())
        failed = []
        for variant in Session.VARIANTS:
            target = Path(tmp) / f"{variant}.pdf"
            try:
                result = session.export_pdf(target, variant=variant)
                if not result.get("ok"):
                    failed.append(f"{variant}: {'; '.join(e.get('text', '') for e in result.get('errors', []))}")
                elif not target.read_bytes().startswith(b"%PDF"):
                    failed.append(f"{variant}: no PDF written")
            except Exception as exc:  # noqa: BLE001 - every variant is reported
                failed.append(f"{variant}: {type(exc).__name__}: {exc}")
        return " | ".join(failed)


def update_check() -> str:
    """Empty string when the update address gives the update file."""
    from scriptorum.api.net import UPDATE_FILE, NetworkGate
    from scriptorum.core import updates

    data = NetworkGate().fetch(UPDATE_FILE, updates.UPDATE_URL)
    state = updates.read_file(data, "0.0.1", url=updates.UPDATE_URL)["state"]
    return "" if state in (updates.NEWER, updates.CURRENT) else f"the update file was not accepted ({state})"


def main(argv: list) -> int:
    check = export_check if "--scriptorum-export-check" in argv else update_check
    report = Path(argv[-1])
    try:
        reason = check()
    except Exception:  # noqa: BLE001 - written to the report, not a message box
        reason = traceback.format_exc()[-3000:]
    report.write_text(reason or "ok", "utf-8")
    return 1 if reason else 0
