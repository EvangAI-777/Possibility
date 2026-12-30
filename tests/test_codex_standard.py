"""The Codex Standard is in CLAUDE.md, with the same words as in Fun-Innovation and Blended.

It reads only this repository's own copy: every repository works on its own.
"""

import hashlib
import os

ROOT = os.path.join(os.path.dirname(__file__), "..")

# The same in all three repositories. When the standard changes, change it in all three, and this too.
FINGERPRINT = "a7863b869c0852dd"


class TestCodexStandard:
    def test_is_the_same_in_all_three_repositories(self):
        with open(os.path.join(ROOT, "CLAUDE.md"), encoding="utf-8") as file:
            text = file.read()
        start, end = "<!-- codex-standard:start", "<!-- codex-standard:end -->"
        assert text.count(start) == text.count(end) == 1
        standard = text[text.index(start):text.index(end)]
        for step in range(9):
            assert f"\n### {step}. " in standard, f"step {step} is missing"
        # Blended writes Charles where the other two write Charlie
        words = " ".join(standard.replace("Charles", "Charlie").split())
        found = hashlib.sha256(words.encode()).hexdigest()[:16]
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
