"""Every version number and every test count in this repository, and all the places that repeat one.

    python3 tests/versions.py                    checks all of them
    python3 tests/versions.py Possibility 1.2.0  gives something a new version, everywhere
    python3 tests/versions.py --counts           counts the tests and corrects the total and the count of each file

The check fails when a place is behind, and when a version stands somewhere that isn't listed here. The plans in `Future/`
name versions that don't exist yet, so they aren't looked at. Counting needs pytest and `npm ci`.
"""

import collections
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
AGENTS, PROTOCOLS = "Auto AI/AGENTS.md", "Auto AI/Mind Engineer/M.E. Protocols/mind_engineer"
PY_DOC, JS_DOC = "tests/PYTHON_TESTS.md", "js_tests/JAVASCRIPT_TESTS.md"

# What has a version: the places. {v} is the version, … is anything in between. The first place is where it's set
VERSIONS = {
    "Possibility": [
        ("package.json", '\n  "version": "{v}"'),
        ("package-lock.json", '\n  "name": "possibility",\n  "version": "{v}"'),
        ("package-lock.json", '\n      "name": "possibility",\n      "version": "{v}"'),
    ],
    "Azule": [("Auto AI/Azule/Azule.json", '"version": "{v}"'), (AGENTS, "Azule's module … gem, v{v})")],
    "Angles": [("Auto AI/Angles/Angles.json", '"version": "{v}"'), (AGENTS, "Angles' module … gem, v{v})")],
    "Shen": [
        ("Auto AI/Shen/Shen.json", '"version": "{v}"'),
        ("Auto AI/Shen/SHEN.md", "| **Version** | {v} |"),
        (AGENTS, "Shen (Google Gemini gem, v{v})"),
    ],
    "Mind Engineer": [
        ("Auto AI/Mind Engineer/Mind_Engineer.json", '"version": "{v}"'), (AGENTS, "The Mind Engineer … gem, v{v})")],
    "Hardware Protocol": [(f"{PROTOCOLS}_hardware_protocol.json", '"version": "{v}"')],
    "Separation Protocol": [(f"{PROTOCOLS}_separation_protocol.json", '"version": "{v}"')],
    "Spiritual Protocol": [(f"{PROTOCOLS}_spiritual_protocol.json", '"version": "{v}"')],
    "Omni Writer": [
        ("Auto AI/Omni Writer/Omni_Writer.json", '\n  "version": "{v}"'),
        ("Auto AI/Omni Writer/OMNI_WRITER.md", "| **Version** | {v} |"),
        (AGENTS, "Omni Writer … agent, v{v})"),
    ],
    "Handshake Copilot": [
        ("React Component Artifacts/handshake_copilot.jsx", "Competition Demo · v{v}<"),
        ("HTML Files/handshake_copilot.html", "Competition Demo · v{v}<"),
        ("HTML Files/TOOLS.md", "Competition demo (v{v})"),
    ],
    "Resonance Engine": [("HTML Files/meta_debug.html", "Resonance Engine v{v} |")],
    "Governance Terminal": [("React Component Artifacts/governance_simulator.jsx", "Terminal-v{v}")],
}
# Lines that name a version of something else, as an example
OTHER = (("CLAUDE.md", "Fetch the v2.4 release notes page"),)
VERSION = r"\d+\.\d+(?:\.\d+)?"
# How versions are written here: v1.2, "version": "1.2", **Version** | 1.2
WRITTEN = re.compile(rf'(?:\bv|"version": "|\*\*Version:?\*\*:? ?\|? ?)({VERSION})', re.IGNORECASE)


def text(file):
    return (ROOT / file).read_text(encoding="utf-8")


def pattern(place):
    """The place as a regular expression. Its one group is the number."""
    known = {"…": r"[^\n]*?", "{v}": rf"(?<![\d.])({VERSION})(?!\.?\d)", "{n}": r"(?<![\d.])(\d+)(?!\d)"}
    return re.compile("".join(known.get(part, re.escape(part)) for part in re.split(r"(…|\{v\}|\{n\})", place)))


def write(file, place, number):
    old = text(file)
    new = pattern(place).sub(lambda m: m[0][:m.start(1) - m.start()] + str(number) + m[0][m.end(1) - m.start():], old)
    if new != old:
        (ROOT / file).write_text(new, encoding="utf-8", newline="")
        print(f"  {file}: {place.strip()} -> {number}")


def current(name):
    file, place = VERSIONS[name][0]
    return pattern(place).search(text(file))[1]


def behind(places, number, what):
    problems = []
    for file, place in places:
        matches = list(pattern(place).finditer(text(file)))
        if not matches:
            problems.append(f"{file}: \"{place.strip()}\" isn't there any more ({what})")
        problems += [f"{file}: \"{place.strip()}\" says {m[1]}, and {what} is {number}" for m in matches if m[1] != str(number)]
    return problems


def tracked():
    names = subprocess.run(["git", "ls-files", "-z", "--cached", "--others", "--exclude-standard"], cwd=ROOT,
                           capture_output=True, check=True).stdout.decode()
    return [name for name in names.split("\0") if name and (ROOT / name).is_file()]


def check_versions():
    problems = []
    for name, places in VERSIONS.items():
        problems += behind(places, current(name), name)
    for file in tracked():
        if file.startswith(("Future/", "Archive/")) or file in (
                "package-lock.json", "tests/versions.py", "tests/test_versions.py", "tests/test_release.py"):
            continue
        if not re.search(r"\.(md|html|jsx?|json|py)$", file):
            continue
        content = text(file)
        spans = [m.span() for places in VERSIONS.values() for name, place in places if name == file
                 for m in pattern(place).finditer(content)]
        spans += [m.span() for name, words in OTHER if name == file for m in re.finditer(re.escape(words), content)]
        for m in WRITTEN.finditer(content):
            if not any(start <= m.start(1) and m.end(1) <= end for start, end in spans):
                line = content.count("\n", 0, m.start()) + 1
                problems.append(f"{file}:{line}: \"{m[0]}\" isn't in tests/versions.py")
    return problems


def count_python():
    """{test file: {class: number of tests}}"""
    result = subprocess.run([sys.executable, "-m", "pytest", "tests", "--collect-only", "-q", "-p", "no:cacheprovider"],
                            cwd=ROOT, capture_output=True, text=True)
    if result.returncode:
        sys.exit(f"The Python tests can't be counted:\n{result.stdout[-1500:]}")
    files = collections.defaultdict(collections.Counter)
    for file, group in re.findall(r"^tests/(\w+\.py)::(\w+)", result.stdout, re.MULTILINE):
        files[file][group] += 1
    return files


def count_javascript():
    """{test file: {group: number of tests}}. Jest starts, and runs none of them"""
    npx = shutil.which("npx")
    if not npx or not (ROOT / "node_modules").exists():
        sys.exit("Counting the JavaScript tests needs Node and `npm ci`")
    result = subprocess.run([npx, "jest", "--json", "--testNamePattern=^$"], cwd=ROOT, capture_output=True, text=True,
                            encoding="utf-8")
    files = {}
    for one in json.loads(result.stdout)["testResults"]:
        if not one["assertionResults"]:
            sys.exit(f"{one['name']} can't be counted: {one['message'][-1500:]}")
        files[re.split(r"[\\/]", one["name"])[-1]] = collections.Counter(
            (test["ancestorTitles"] or [test["title"]])[-1] for test in one["assertionResults"])
    return files


def count_places(python, javascript):
    """Every total and every count of a test file: (its places, the number, what it is)"""
    py, js = (sum(sum(groups.values()) for groups in files.values()) for files in (python, javascript or {}))
    yield [("README.md", "### Python Test Suite — {n} tests"), (PY_DOC, "**{n} tests** across")], py, "the number of Python tests"
    yield [("README.md", "\n{n} test files covering HOME"), (PY_DOC, "tests** across {n} test files")], len(python), "the number of Python test files"
    for file, groups in python.items():
        yield [(PY_DOC, f"## `{file}` — {{n}} test"), ("CLAUDE.md", f"── {file}…→ {{n}} test")], sum(groups.values()), f"the number of tests in {file}"
    if javascript is None:
        return
    yield [("README.md", "**{n} tests** across Python and JavaScript")], py + js, "the number of all tests"
    yield [("README.md", "### JavaScript Test Suite — {n} tests"), (JS_DOC, "**{n} tests** across"),
           ("CLAUDE.md", "test files]… → {n} tests")], js, "the number of JavaScript tests"
    yield [("README.md", "\n{n} test files covering all React"), (JS_DOC, "tests** across {n} test files"),
           ("CLAUDE.md", "── [{n} test files]")], len(javascript), "the number of JavaScript test files"
    for file, groups in javascript.items():
        yield [(JS_DOC, f"## `{file}` — {{n}} test")], sum(groups.values()), f"the number of tests in {file}"


def check_groups(doc, files):
    """The counts of the groups inside a test file: each is right, and together they are all of the file's tests."""
    problems, sections = [], re.split(r"\n## `", text(doc))[1:]
    for section in sections:
        file = section.split("`")[0]
        if file not in files:
            continue
        listed = {name: int(number) for name, number in re.findall(r"^- \*\*(.+?)\*\* \((\d+) tests?\)", section, re.MULTILINE)}
        for name, number in listed.items():
            real = [found for group, found in files[file].items() if group == name or group.endswith(f" {name}")]
            if len(real) == 1 and real[0] != number:
                problems.append(f"{doc}: {file}, {name} says {number}, and it has {real[0]}")
        total = sum(files[file].values())
        if listed and len(listed) == len(re.findall(r"^- ", section, re.MULTILINE)) and sum(listed.values()) != total:
            problems.append(f"{doc}: the groups of {file} add up to {sum(listed.values())}, and it has {total} tests")
    return problems


def check_counts(python, javascript=None):
    problems = [problem for places in count_places(python, javascript) for problem in behind(*places)]
    return problems + check_groups(PY_DOC, python) + check_groups(JS_DOC, javascript or {})


def main(arguments):
    python, javascript = count_python(), count_javascript()
    if arguments == ["--counts"]:
        for places, number, _ in count_places(python, javascript):
            for place in places:
                write(*place, number)
    elif len(arguments) == 2:
        name, version = arguments
        if name not in VERSIONS or not re.fullmatch(VERSION, version):
            sys.exit(f"Give one of these and a version such as 1.2.0: {', '.join(VERSIONS)}")
        for place in VERSIONS[name]:
            write(*place, version)
    elif arguments:
        sys.exit(__doc__)
    problems = check_versions() + check_counts(python, javascript)
    if problems:
        sys.exit("\n".join(problems))
    print(f"All {len(VERSIONS)} versions and the counts of {len(python) + len(javascript)} test files are the same everywhere")


if __name__ == "__main__":
    main(sys.argv[1:])
