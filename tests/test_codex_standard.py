"""The Codex Standard is in CLAUDE.md, with the same words as in Fun-Innovation and Blended.

The tests look at this repository. `python3 tests/test_codex_standard.py` compares the three real copies on GitHub, and
.github/workflows/codex-standard.yml does that once a day.
"""

import hashlib
import io
import os
import sys
import urllib.request

ROOT = os.path.join(os.path.dirname(__file__), "..")

# The same in all three repositories. When the standard changes, change it in all three, and this too.
FINGERPRINT = "974940099ad80b9f"
REPOSITORIES = ("Fun-Innovation", "Possibility", "Blended")


def fingerprint(text):
    start, end = "<!-- codex-standard:start", "<!-- codex-standard:end -->"
    if text.count(start) != 1 or text.count(end) != 1:
        raise ValueError("the standard isn't there")
    standard = text[text.index(start):text.index(end)]
    for step in range(9):
        if f"\n### {step}. " not in standard:
            raise ValueError(f"step {step} is missing")
    # Blended writes Charles where the other two write Charlie
    words = " ".join(standard.replace("Charles", "Charlie").split())
    return hashlib.sha256(words.encode()).hexdigest()[:16]


def compare_on_github():
    """The real copies on main, next to each other. A repository that was forgotten shows up here."""
    found, broken = {}, False
    for name in REPOSITORIES:
        url = f"https://raw.githubusercontent.com/EvangAI-777/{name}/main/CLAUDE.md"
        with urllib.request.urlopen(url, timeout=30) as answer:
            text = answer.read().decode("utf-8")
        try:
            found[name] = fingerprint(text)
        except ValueError as problem:
            found[name] = str(problem)
            broken = True
        print(f"{name}: {found[name]}")
    return not broken and len(set(found.values())) == 1


class TestCodexStandard:
    def test_is_the_same_in_all_three_repositories(self):
        with open(os.path.join(ROOT, "CLAUDE.md"), encoding="utf-8") as file:
            found = fingerprint(file.read())
        assert found == FINGERPRINT, f"The Codex Standard changed here. Change all three repositories, and put {found} into the check of each"

    def test_what_belongs_to_it_is_here(self):
        def read(*path):
            with open(os.path.join(ROOT, *path), encoding="utf-8") as file:
                return file.read()

        assert "### The Codex Standard in Possibility" in read("CLAUDE.md")
        template = read(".github", "PULL_REQUEST_TEMPLATE.md")
        assert "- [ ] The Codex Standard in `CLAUDE.md` was followed, steps 0 to 8" in template
        # Codex reads this one by itself
        agents = read("AGENTS.md")
        assert "## The Codex Standard" in agents and "## Review guidelines" in agents

    def test_the_comparison_notices_what_is_wrong(self, monkeypatch, capsys):
        with open(os.path.join(ROOT, "CLAUDE.md"), encoding="utf-8") as file:
            good = file.read()
        changed, without = good.replace("### 0. Always", "### 0. Always\n\nMore."), good.replace("codex-standard:start", "")

        def answers(*texts):
            copies = iter(texts)
            monkeypatch.setattr(urllib.request, "urlopen", lambda *a, **k: io.BytesIO(next(copies).encode()))
            return compare_on_github()

        assert answers(good, good, good)
        assert not answers(good, changed, good)
        assert not answers(good, good, without)
        assert not answers(without, without, without), "three broken copies are not the same standard"


if __name__ == "__main__":
    sys.exit(0 if compare_on_github() else "The Codex Standard is not the same in all three repositories")
