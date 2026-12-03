"""0.8.1, the bug-fix release. Test Plan rows (claude/Test Plan — added tests,
0.8): T-BUILD-35 to 37, T-UI-60, T-REL-16, T-REL-17, T-LOOK-16.
"""

from __future__ import annotations

import io
import re
import ssl
import urllib.error
from pathlib import Path

import pytest
from pypdf import PdfReader

from scriptorum.api import net
from scriptorum.core import packs, updates
from scriptorum.core.i18n import Strings
from scriptorum.core.recent import RecentFiles
from scriptorum.core.session import Session, _align
from tests.conftest import pack_sample

ROOT = Path(__file__).resolve().parents[1]
BUNDLED = ROOT / "scriptorum" / "bundled"
THEMES = ("vaesen", "plain", "legends-and-lattes", "call-of-cthulhu", "whfrp", "the-one-ring", "wh40krp", "rogue-trader")


@pytest.fixture
def api(library, tmp_path):
    from scriptorum.api import Api

    session = Session(library, Strings.from_library(library), RecentFiles(tmp_path / "recent.json"), tmp_path / "build",
                      home=tmp_path / "home")
    return Api(session)


def _words(pdf: bytes) -> str:
    return re.sub(r"\s+", "", "".join(p.extract_text() for p in PdfReader(io.BytesIO(pdf)).pages)).lower()


def _open(session, sample, tmp_path, theme=None):
    session.open(pack_sample(sample, tmp_path))
    if theme:
        assert session.set_theme(f"scriptorum.{theme}").get("ok", True)


# --- T-BUILD-35: export in the packaged app --------------------------------------------------

@pytest.mark.integration
def test_T_BUILD_35_every_variant_writes_its_pdf(library):
    """T-BUILD-35: the check the packaged app runs before release."""
    import os
    from scriptorum.core.releasecheck import export_check

    saved = {k: os.environ.get(k) for k in ("SCRIPTORUM_HOME", "SCRIPTORUM_DOCUMENTS")}
    try:
        assert export_check() == ""
    finally:
        for key, value in saved.items():
            os.environ.pop(key, None) if value is None else os.environ.__setitem__(key, value)


@pytest.mark.unit
def test_T_BUILD_35_export_libraries_ship_in_the_app():
    """T-BUILD-35: pypdf is a pinned dependency and is not left out of the package."""
    project = (ROOT / "pyproject.toml").read_text("utf-8")
    dependencies = project.split("dependencies = [", 1)[1].split("\n]", 1)[0]
    spec = (ROOT / "packaging" / "common" / "scriptorum.spec").read_text("utf-8")
    excludes = re.search(r"^excludes = \[(.*)\]$", spec, re.M).group(1)
    for name in ("pypdf", "truststore"):
        assert f'"{name}==' in dependencies
        assert name not in excludes
        assert packs.runtime()[name] == packs.PINNED[name]
    assert "--scriptorum-export-check" in (ROOT / "packaging" / "common" / "smoke_test.py").read_text("utf-8")


# --- T-BUILD-36: an export never fails silently ----------------------------------------------

@pytest.mark.integration
def test_T_BUILD_36_unexpected_failure_says_so(api, tmp_path, monkeypatch):
    assert api.adventure.open(str(pack_sample("m1-basic", tmp_path)))["ok"]
    target = tmp_path / "out.pdf"
    target.write_bytes(b"the older file")

    def boom(*args, **kwargs):
        raise ModuleNotFoundError("No module named 'pypdf'")

    monkeypatch.setattr("scriptorum.core.preflight.check_pdf_fonts", boom)
    reply = api.build.export(str(target), "full")
    assert reply["ok"] is False and reply["key"] == "error.export.failed"
    assert "No file was written" in reply["error"] and "No module named 'pypdf'" in reply["error"]
    assert reply["log"] and Path(reply["log"]).is_file() and reply["log"] in reply["error"]
    assert target.read_bytes() == b"the older file"


# --- T-BUILD-37: Information inside a creature card (#39) ------------------------------------

@pytest.mark.integration
@pytest.mark.parametrize("theme", THEMES)
def test_T_BUILD_37_creature_card_prints_its_information(session, tmp_path, theme):
    _open(session, "m4-look", tmp_path, theme)
    session.set_chapter_text(0, '#scene(title: "The weir")[\n#card(entry: "c-nacken")[\n'
                             '#information(variant: "secret")[It fears the iron kettle.]\n]\n]\n')
    full = session.build("pdf")
    assert full.ok, full.errors
    words = _words(full.output[0])
    assert "itfearstheironkettle." in words and "whattheyknow" in words
    assert session.match_pages()[1] == []
    session.set_chapter_text(0, '#scene(title: "The weir")[\n#card(entry: "c-nacken")[\n]\n]\n')
    empty = session.build("pdf")
    assert empty.ok and "whattheyknow" not in _words(empty.output[0])


# --- T-UI-60: a block not found on the pages (#40) -------------------------------------------

@pytest.mark.unit
def test_T_UI_60_the_dropped_inner_block_is_the_one_left_out():
    expected = ["scene", "card", "information", "information", "read-aloud"]
    depths = [1, 2, 3, 2, 2]
    found = ["scene", "card", "information", "read-aloud"]
    assert _align(expected, depths, found) == {0: 0, 1: 1, 3: 2, 4: 3}
    # An extra mark (a mention printed from a codex entry) is passed over.
    assert _align(["card", "mention"], [1, 1], ["card", "mention", "mention"]) == {0: 0, 1: 2}


@pytest.mark.integration
def test_T_UI_60_others_stay_clickable_and_the_block_is_named(api, tmp_path, monkeypatch):
    assert api.adventure.open(str(pack_sample("m1-basic", tmp_path)))["ok"]
    session = api.session
    whole = session.build("svg")
    assert whole.ok
    complete, none = session.match_pages()
    assert none == [] and len(complete) > 3
    lost = next(i for i, e in enumerate(complete) if e["kind"] == "information")
    positions = session.builder.positions()
    del positions[lost]
    monkeypatch.setattr(session.builder, "positions", lambda: positions)
    found, missing = session.match_pages()
    assert [(e["kind"], e["path"]) for e in found] == [(e["kind"], e["path"]) for i, e in enumerate(complete) if i != lost]
    text = session.problem_json(missing[0])["text"]
    assert len(missing) == 1 and "Not found on the pages" in text and "Information" in text and "Line" in text
    reply = api.build.preview()
    assert reply["ok"] and reply["elements"] and any("Not found on the pages" in w["text"] for w in reply["warnings"])


@pytest.mark.integration
@pytest.mark.parametrize("sample", ("m1-basic", "m2-full", "m3-world", "m3-handouts", "m4-look",
                                    "m5-plain", "m5-print", "m5-access", "m6-clues", "example-jattens-skuld"))
def test_T_UI_60_samples_have_every_block_on_the_pages(session, tmp_path, sample):
    _open(session, sample, tmp_path)
    assert session.build("svg").ok
    found, missing = session.match_pages()
    assert found and [session.problem_json(p)["text"] for p in missing] == []


# --- T-REL-16: certificates (#38) ------------------------------------------------------------

@pytest.mark.unit
def test_T_REL_16_operating_system_certificates_only_in_the_gate(monkeypatch):
    import truststore

    seen = {}

    def refused(request, timeout=None, context=None):
        seen["context"] = context
        raise urllib.error.URLError(ssl.SSLCertVerificationError("unable to get local issuer certificate"))

    monkeypatch.setattr(net.urllib.request, "urlopen", refused)
    gate = net.NetworkGate()
    url = "https://example.org/scriptorum-update.json"
    result = updates.check("0.8.1", url, gate.reader_for(net.UPDATE_FILE))
    assert result["state"] == updates.CERTIFICATE
    assert isinstance(seen["context"], truststore.SSLContext)
    assert ssl.SSLContext is not truststore.SSLContext   # nothing injected into the rest of the app


@pytest.mark.unit
def test_T_REL_16_certificate_fault_has_its_own_message(library, monkeypatch):
    def offline(request, timeout=None, context=None):
        raise urllib.error.URLError("no route")

    monkeypatch.setattr(net.urllib.request, "urlopen", offline)
    url = "https://example.org/scriptorum-update.json"
    assert updates.check("0.8.1", url, net.NetworkGate().reader_for(net.UPDATE_FILE))["state"] == updates.UNREACHABLE

    def fault(address):
        raise net.CertificateFault("bad")

    with pytest.raises(updates.InstallError) as refused:
        updates.install({"url": url}, None, fault)
    assert refused.value.reason == "certificate"
    strings = Strings.from_library(library)
    assert "certificate could not be checked" in strings.t("update.certificate")
    assert strings.t("update.installCertificate") != "update.installCertificate"
    app = (ROOT / "ui-src" / "app.ts").read_text("utf-8")
    assert 't("update.certificate")' in app and 't("update.installCertificate")' in app


# --- T-REL-17: the packaged app asks once --------------------------------------------------

@pytest.mark.unit
def test_T_REL_17_installers_job_makes_one_real_request():
    smoke = (ROOT / "packaging" / "common" / "smoke_test.py").read_text("utf-8")
    workflow = (ROOT / ".github" / "workflows" / "installers.yml").read_text("utf-8")
    assert "--scriptorum-update-check" in smoke and 'SCRIPTORUM_NETWORK_CHECK: "1"' in workflow


# --- T-LOOK-16: WH40KRP (#36) ---------------------------------------------------------------

@pytest.mark.integration
def test_T_LOOK_16_one_skull_and_readable_scene_line(session, tmp_path):
    folder = BUNDLED / "scriptorum.wh40krp" / "templates"
    style = (folder / "_style.typ").read_text("utf-8")
    assert 'ornament("skull.svg"' not in style
    assert style.rsplit("#let scene-number", 1)[1].startswith("(text-body) = text(font: fonts.label")
    _open(session, "m4-look", tmp_path, "wh40krp")
    built = session.build("pdf")
    assert built.ok, built.errors
    assert "scene1" in _words(built.output[0])
