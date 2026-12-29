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
- [ ] What the site leaves out: nothing on a deployed page points to a folder that `deploy-pages.yml` removes
- [ ] Both copies of the Claude API call (`callClaude.js` and `REACTOR.html`) changed together
- [ ] Auto AI: the JSON files are valid, and the `.md` files they name exist
- [ ] Python files started from the command line, with wrong input too
- [ ] Test counts match in `README.md`, `CLAUDE.md`, `PYTHON_TESTS.md` and `JAVASCRIPT_TESTS.md`
- [ ] Every member for every kind of issue: all pages, agents or components of that kind were checked, not only the one that came up
- [ ] Refused sites: none, or allowed by Charlie and the step run again from the start

After merging: the Pages deploy is through, and the live home page opens.

---

*Written, committed, pushed. First try.*
