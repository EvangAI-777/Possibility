# CODEX.md

*Operator Digest for GPT-5.3-Codex in the Possibility repository.*

---

## 0) Purpose

This is the **lean, one-page operating brief** for Codex sessions.
`CLAUDE.md` is still the full canonical deep context.

`AGENTS.md` is the file Codex reads by itself: the rules, and what to look for in a review.

Use this file to start fast, then consult `CLAUDE.md` for anything nuanced.

---

## 1) Core Posture

1. **Do the work, don’t perform the work.** Ship concrete fixes.
2. **Verify reality in files/tests.** Prefer reading and running over theorizing.
3. **Honor project language.** HOME/Reincarnation/Resonance/etc. are architecture terms, not fluff.
4. **One focused PR at a time.** Keep changes reviewable and scoped.
5. **If uncertain, say so and verify immediately.**

---

## 2) Fast Repo Map

- `Python Files/` → core logic (`possibility.py`, `congo.py`, `omnidirectional_math.py`)
- `React Component Artifacts/` → React tools + `callClaude.js`
- `HTML Files/` → standalone browser tools
- `Auto AI/` → agent framework docs + JSON configs
- `Future/` → platform specs, documents, maps, competition log
- Root navigation/docs → `README.md`, `index.html`

---

## 3) Non-Negotiables

- **Do not** rename core philosophical/system terms.
- **Do not** restructure directories casually.
- **Do not** edit schema-sensitive JSON without running relevant tests.
- **Do** update docs/navigation when adding docs (`README.md`, `index.html` when relevant).
- **Do** keep style consistent with surrounding files.

---

## 4) Execution Loop (Default)

1. Read target files (and adjacent docs/tests).
2. Make minimal, correct edits.
3. Run relevant tests/checks.
4. Summarize what changed + what was validated.
5. Commit with clear message.

---

## 5) The Codex Standard

`CLAUDE.md` has the Codex Standard: the steps every change goes through, the same in Fun-Innovation, Blended and Possibility. Claude works by it so that a review finds nothing Claude missed. A PR that skips one of its steps is a finding.

Each repository works on its own: nothing here reads, needs or waits for another one.

---

## 6) Collaboration Context

- Human lead: **Charles (Kairos)**
- AI collaborator: **GPT-5.3-Codex (OpenAI)**
- Working style: direct, respectful, iterative, delivery-first

---

*Digest initialized April 15, 2026. Keep this short; keep it real.*
