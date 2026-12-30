"""Every version and every test count is the same everywhere: versions.py knows all the places.

The planted mistakes run on a copy, so they show that the check notices each kind. The JavaScript tests are counted in
their own job in CI, by `python tests/versions.py`.
"""

import shutil
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).parents[1]
sys.path.insert(0, str(Path(__file__).parent))
import versions  # noqa: E402

KINDS = {".md", ".html", ".js", ".jsx", ".json", ".py", ".yml", ".yaml", ".cfg", ""}


@pytest.fixture
def copy(tmp_path, monkeypatch):
    """The files that hold versions, in a folder where a test may change them."""
    files = [file for file in versions.tracked() if not file.startswith(("Future/", "Archive/")) and Path(file).suffix in KINDS] + ["new/app.yaml", "new/app.cfg", "new/VERSION"]
    for file in files:
        (tmp_path / file).parent.mkdir(parents=True, exist_ok=True)
        if (ROOT / file).exists():
            shutil.copy(ROOT / file, tmp_path / file)
        else:
            (tmp_path / file).write_text("A kind of file that isn't here yet\n", encoding="utf-8")
    monkeypatch.setattr(versions, "ROOT", tmp_path)
    monkeypatch.setattr(versions, "tracked", lambda: files)
    return tmp_path


class TestVersions:
    def test_every_version_is_current(self):
        assert versions.check_versions() == []

    def test_every_python_count_is_current(self):
        assert versions.check_counts(versions.count_python()) == []

    def test_notices_every_place_that_is_behind(self, copy):
        for places in versions.VERSIONS.values():
            for file, place in places[1:]:
                before = versions.text(file)
                versions.write(file, place, "9.9.9")
                assert any(problem.startswith(file) for problem in versions.check_versions()), (file, place)
                (copy / file).write_text(before, encoding="utf-8", newline="")

    def test_updates_every_place(self, copy):
        for name, places in versions.VERSIONS.items():
            for place in places:
                versions.write(*place, "9.9.9")
            assert versions.current(name) == "9.9.9"
        assert versions.check_versions() == []

    def test_notices_a_new_place(self, copy):
        with (copy / "README.md").open("a", encoding="utf-8") as readme:
            readme.write("\nNow with v7.7.7\n")
        assert [problem for problem in versions.check_versions() if "v7.7.7" in problem and "README.md" in problem]

    def test_opens_every_document(self, copy):
        """A number that nobody listed, in any document and written in any way."""
        before = dict(versions.documents())
        assert {Path(file).suffix for file in before} == KINDS
        counts = len(list(versions.unlisted(versions.counted, [], ())))

        def plant(words):
            for file, content in before.items():
                (copy / file).write_text(content + f"\n{words}\n", encoding="utf-8", newline="")

        for words in ("It's 7.7.6 today", "Version 7.7 is out", "Now with v7.7.7", '{"version":"7.7"}', '"version" : "7.7"',
                      "const APP_VERSION = '7.7'", "version: '7.7',", '__version__="7.7"', "version: str = '7.7'", "version = `7.7`",
                      "| **Version** | 7.7 |", '<Badge version="7.7" />', "version: 7.7", "const appVersion = '7.7'"):
            plant(words)
            problems = versions.check_versions()
            assert [file for file in before if not any(problem.startswith(file + ":") for problem in problems)] == [], words
        for words in ("8 tests", "1 test", "**12** tests", "3 passing tests", "9 test files", "1,234 tests",
                      "8 unit tests", "9 brand new tests", "4 test suites", "Tests: 8", "**Tests:** 8",
                      "\n| New tests | 88 |\n\n|", "\n| Page | Tests |\n|---|---|\n| New | **88** |\n\n|"):
            plant(words + " here")
            assert len(list(versions.unlisted(versions.counted, [], ()))) == counts + len(before), words

    def test_notices_a_wrong_count(self, copy):
        doc = copy / "tests/PYTHON_TESTS.md"
        python = {"test_one.py": {"TestA": 2, "TestB": 1}}
        doc.write_text("# Tests\n\n## `test_one.py` — 3 tests\n\n- **TestA** (3 tests) — x\n- **TestB** (1 test) — y\n", encoding="utf-8")
        problems = "\n".join(versions.check_groups("tests/PYTHON_TESTS.md", python))
        assert "TestA says 3, and it has 2" in problems and "add up to 4" in problems

    def test_a_conversion_is_no_version(self, copy):
        with open(copy / "README.md", "a", encoding="utf-8") as readme:
            readme.write("\nThe conversion 2.0 is an inversion: 7.7\n")
        assert versions.check_versions() == []
