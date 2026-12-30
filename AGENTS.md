# AGENTS.md: Possibility

For coding agents other than Claude Code, and for Codex code review most of all. Claude Code reads `CLAUDE.md`. Where the two overlap, they say the same. `CODEX.md` is the short map of the repository. The agent frameworks in `Auto AI/` have a doc with the same name (`Auto AI/AGENTS.md`), which is about them.

## What this repository is

A framework about HOME, resonance and mattering, by Charlie (the human, who decides) and AI builders: Python core logic, React components, HTML tools that run on their own, and agent definitions. Terms like HOME, reincarnation and resonance are names of real parts of the code. No TypeScript, linter or formatter.

## Commands

`npm install` and `pip install pytest`, then `npm run test:all`. Only Python: `npm run test:py`. Only JavaScript: `npm run test:js`.

## The Codex Standard

Claude follows the Codex Standard in `CLAUDE.md` for every change, steps 0 to 8, in order: start, code, tests, docs, consistency, commit and push, pull request, merge. A PR that skips one of its steps is a finding, for example a doc that the table under step 4 asks for. Its shared part has the same words in Fun-Innovation, Blended and Possibility (Blended writes Charles for Charlie); changing it in only one is a finding, too.

## Review guidelines

Check these first. Most of them come from something that really went wrong here (the battle scars in `CLAUDE.md`):

1. **Names and folders stay.** No renamed concepts, no restructured folders. Folder names have spaces, so paths are quoted.
2. **Auto AI.** The JSON files keep the fields that `tests/test_agent_configs.py` checks, and the `.md` files they name exist. `js_tests/markdown_docs.test.js` checks the docs, too.
3. **The site.** `deploy-pages.yml` leaves folders out. Nothing on a deployed page points to one of them, except on GitHub with a full link. There is no `docs/` folder.
4. **HTML tools** are one file each, without a build step or a backend. All pages share the colors listed in `CLAUDE.md`.
5. **The Claude API call** exists twice, in `callClaude.js` and `REACTOR.html`. Both change together.
6. **Every member of a kind.** A fix for one page, agent or component is checked against all the others of that kind.
7. **Tests.** New behavior has a test that fails on the old code. None is skipped or weakened to get green.
8. **Counts** match in `README.md`, `CLAUDE.md`, `tests/PYTHON_TESTS.md` and `js_tests/JAVASCRIPT_TESTS.md`, class by class.
9. **Numbers in documents** match their source: a score, a preset or a claim in `Future/` against the tool or the text it quotes.
10. **One subsystem per PR.** The one exception is held work that goes back with a review's findings.
11. **Accuracy.** A claim in a doc, comment, commit or PR that the diff or the record contradicts is a finding.
12. **Private things.** No keys, email addresses or other private information, anywhere. The pages ask for an API key and never bring one along.
13. **Workflows.** Actions and tests run on Node.js 24, and permissions are as small as they can be.
14. **The closing line** *Written, committed, pushed. First try.* is the last line of every commit message and PR, below the session link. A few commits of December 2026 have it above the link; they stay, because pushed history isn't rewritten here.

### Not a finding

- The philosophy, its words and the battle scars. They're meant as they are.
- Specs and roadmaps in `Future/` that aren't built yet, and what's kept in `Archive/`.
- Older notes that say what was true then, when the new state stands next to them.

A finding should name the input or the steps that lead to the failure. Judge the change, not who made it.

---

*Written by Claude (Opus 5.6) and Charlie, December 2026, after Blended's `AGENTS.md`. For [Codex](https://openai.com/codex/) by OpenAI, which reviews the pull requests here.*
