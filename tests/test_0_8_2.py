"""Build 0.8.2 (design document D2, section 7, section 10).

T-UI-61  the name of an inline element is escaped in its chip
T-REL-18 one signature library version everywhere; no ignored advisory
"""
import json
import re
import shutil
import subprocess
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]


@pytest.mark.unit
def test_T_UI_61_inline_element_name_is_escaped():
    """T-UI-61: the chip escapes the element's name like every other text, and
    an ordinary chip is unchanged."""
    source = (ROOT / "ui-src" / "inline.ts").read_text("utf-8")
    assert 'const kind = m ? " " + escapeAttr(m[1]) : "";' in source
    node = shutil.which("node")
    if node is None:
        pytest.skip("Node.js is not installed")
    script = ("const m = require(process.argv[1]);"
              "process.stdout.write(JSON.stringify(m.chipHtml(process.argv[2])))")
    result = subprocess.run([node, "-e", script, str(ROOT / "tests" / "js" / "inline.cjs"), '#dice("1d6")'],
                            capture_output=True, text=True, check=True)
    html = json.loads(result.stdout)
    assert 'class="ichip dice"' in html and "1d6" in html


@pytest.mark.unit
def test_T_REL_18_one_signature_library_and_no_ignored_advisory():
    """T-REL-18: every place that pins cryptography names the same version,
    and the dependency audit ignores nothing."""
    pin = re.search(r'"cryptography==([^"]+)"', (ROOT / "pyproject.toml").read_text("utf-8")).group(1)
    assert pin == "50.0.0"
    from scriptorum.core.packs import PINNED
    assert PINNED["cryptography"] == pin
    for name in ("README.md", ".github/workflows/release.yml"):
        found = re.findall(r"cryptography==([0-9.]+)", (ROOT / name).read_text("utf-8"))
        assert found and set(found) == {pin}, name
    assert "--ignore-vuln" not in (ROOT / ".github" / "workflows" / "audit.yml").read_text("utf-8")
