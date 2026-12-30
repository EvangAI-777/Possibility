"""Tries the zip of a release the way somebody would who downloaded it.

    python3 tests/try_release.py possibility.zip

It unpacks the zip into an empty folder. Every web page has to open in Chrome without a script error, every link
between them has to work, and every Python program has to run. The release workflow runs it before it publishes.
"""

import html.parser
import os
import re
import shutil
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path
from urllib.parse import unquote


class Links(html.parser.HTMLParser):
    """Collects what a page links to and loads."""

    def __init__(self):
        super().__init__()
        self.found = []

    def handle_starttag(self, tag, attrs):
        self.found += [value for name, value in attrs if name in ("href", "src") and value]


def broken_links(page):
    links = Links()
    links.feed(page.read_text(encoding="utf-8"))
    local = [link for link in links.found if not re.match(r"[a-z]+:|//|#", link, re.IGNORECASE)]
    return [link for link in local if not (page.parent / unquote(re.split("[?#]", link)[0])).exists()]


def script_errors(chrome, page, profile):
    result = subprocess.run(
        [chrome, "--headless=new", "--no-sandbox", "--disable-gpu",
         "--disable-component-update", "--disable-background-networking", f"--user-data-dir={profile}",
         "--enable-logging=stderr", "--virtual-time-budget=10000", "--dump-dom", page.as_uri()],
        capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=90)
    errors = re.findall(r'CONSOLE.*?"(Uncaught.*)', result.stderr)
    if "</body>" not in result.stdout:
        errors.append(f"the page never opened (exit code {result.returncode})")
    return errors


def main(archive):
    chrome = next(filter(None, map(shutil.which, ("google-chrome", "chromium", "chrome"))), None)
    if not chrome:
        sys.exit("This needs Chrome or Chromium")
    problems = []
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as folder:
        with zipfile.ZipFile(archive) as file:
            file.extractall(folder)
        root = Path(folder, "possibility")
        pages, programs = sorted(root.rglob("*.html")), sorted(root.rglob("*.py"))
        if not (root / "index.html").exists() or len(pages) < 2 or not programs:
            sys.exit("The home page, the other pages or the Python programs are missing")
        for number, page in enumerate(pages):
            found = [f"links to {link}, which isn't there" for link in broken_links(page)]
            found += script_errors(chrome, page, Path(folder, f"profile{number}"))
            print("FAIL" if found else "ok", page.relative_to(root))
            problems += [f"{page.name}: {problem}" for problem in found]
        for program in programs:
            env = {**os.environ, "PYTHONIOENCODING": "utf-8", "PYTHONDONTWRITEBYTECODE": "1"}
            result = subprocess.run([sys.executable, str(program)], stdin=subprocess.DEVNULL, capture_output=True,
                                    text=True, encoding="utf-8", timeout=60, env=env)
            good = result.returncode == 0 and result.stdout.strip()
            print("ok" if good else "FAIL", program.relative_to(root))
            if not good:
                problems.append(f"{program.name}: exit code {result.returncode} {result.stderr[-500:]}")
    if problems:
        sys.exit("\n".join(problems))
    print(f"{len(pages)} pages and {len(programs)} programs work")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(sys.argv[1])
