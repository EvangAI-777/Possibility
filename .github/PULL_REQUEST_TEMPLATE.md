## Summary


## Test plan

<!-- Tick what was really done. Take out what this PR doesn't need, and say what wasn't checked. -->

- [ ] `npm run test:all` (how many tests, Python and JavaScript?)
- [ ] New tests fail on the old code, and nothing was skipped without a reason

**The home page** (`index.html`, "Not touched" if it wasn't)

- [ ] Opened in a browser, wide and narrow: no errors in the console, and the shared colors
- [ ] Every card and link clicked, and every page in `HTML Files/` that should be on it is
- [ ] What it says about each project is still true

**The ones that are easy to forget**

- [ ] The HTML tools this touches, opened and used with mouse and keyboard, not only in jsdom
- [ ] The pictures were looked at by eye, next to the page as it was before
- [ ] What the site leaves out: nothing on a deployed page points to a folder that `deploy-pages.yml` removes
- [ ] Both copies of the Claude API call (`callClaude.js` and `REACTOR.html`) changed together
- [ ] Auto AI: the JSON files are valid, and the `.md` files they name exist
- [ ] Python files started from the command line, with wrong input too
- [ ] The zip of a release: `python tests/try_release.py possibility.zip`, when a page, a program, a component or `release.yml` changed
- [ ] Every version and test count is current: `python tests/versions.py`
- [ ] Test counts match in `README.md`, `CLAUDE.md`, `PYTHON_TESTS.md` and `JAVASCRIPT_TESTS.md`
- [ ] Every member for every kind of issue: all pages, agents or components of that kind were checked, not only the one that came up
- [ ] Refused sites: none, or allowed by Charlie and the step run again from the start

**The Codex Standard**

- [ ] The Codex Standard in `CLAUDE.md` was followed, steps 0 to 8, and a step was only skipped on purpose
- [ ] Every claim here was checked against its source: the diff, the output, the record, the actual words. What isn't verified says so (1.4)
- [ ] Workflows, if any changed: `actionlint`, and the YAML parses (2.4, 2.5)
- [ ] A new check was tried against a planted mistake, and run against the whole repository (3.1, 3.4)
- [ ] The docs table in the Codex Standard was gone through row by row, `AGENTS.md` included (4)
- [ ] The whole diff was read, every line. What was removed still stands somewhere, or Charlie said yes (5)
- [ ] This repository works on its own: nothing here reads, needs or waits for Fun-Innovation or Blended
- [ ] The title and description match the final diff (7.1)

## Check audit

<!-- The very last step before merging, on the newest commit. Read this description from GitHub again and go through every box in it. -->

- [ ] Every test above was really run on the newest commit, or run again if something changed since, and its result is written next to it
- [ ] Every test this PR needs is in the list, the home page and the ones that are easy to forget included
- [ ] Nothing was skipped, or it says what and why
- [ ] What wasn't tested is said, and Charlie knows
- [ ] Docs, credit lines and Claude's memory say what is true now, and the test files, their comments and counts were looked through for old information
- [ ] Nothing found on the way is only in the chat: every list, test and table is up to date, and what waits on the side branch is written down here or goes into the next PR
- [ ] Codex's findings, if there were any: each one checked in the code and answered, and the fixes and everything held for this repository are on this PR. Every thread has its answer and is resolved
- [ ] This template still lists every kind of test we do; what's new got a line
- [ ] CI is green and Codex is clean on the newest commit
- [ ] Waiting was quiet: one check in the background, no PR watched, and no message that only said it's waiting (0)
- [ ] No box is left empty: `gh api repos/EvangAI-777/possibility/pulls/<number> --jq .body | grep -E '^ *- \[ \]'` finds nothing

## After merging

<!-- These can only be done once it's on main, so they're a list and not boxes. Say in the PR how they went. -->

- The tests on `main` are green
- The Pages deploy is through, and the live home page and the changed pages open without errors
- For a release: `possibility.zip` is on it, and works
- The PR isn't watched any more, and the branch is restarted from `main`
- What the next session needs is in the doc it belongs to, and in Claude's memory
- The next PR is made ready from what's held on the branch

---

<!-- When Claude Code opens the PR, its session link goes here. The line below stays the last one. -->

*Written, committed, pushed. First try.*
