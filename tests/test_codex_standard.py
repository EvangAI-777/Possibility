"""The Codex Standard is in CLAUDE.md, with the same words as in Fun-Innovation and Blended."""

import hashlib
import os

ROOT = os.path.join(os.path.dirname(__file__), "..")

# The same in all three repositories. When the standard changes, change it in all three, and this too.
FINGERPRINT = "7253c1ff5494de04"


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
