# MRI book (Persian science book, 77 chapters, 11 volumes): project memory

**Goal (author, 2026-12-24):** rewrite the finished first draft so that it reads like a science book people learn from,
and correct what is inaccurate. Continue until the work is completely done.

Read at the start of every session: `outline/status.md` (exact next step), `outline/decisions.md`; before writing or
reviewing, `outline/readability-standard.md`. Method: `docs/WORKFLOW.md`. Writer: `outline/writer-brief.md`. Reviewers:
`outline/review-brief.md`. Shared facts: `outline/story.md`, `outline/facts/`.

- The approved first draft is `_first_draft/` (read-only).
- Every chapter: plan with inventory, writing, three independent reviews, one list of rulings, round two, close.
- The exact word outranks every other rule of style. No minimum length anywhere.
- Shared files are changed by the coordinator only; glossary and references through `tools/add_term.py`, `tools/add_ref.py`.
- Render one chapter with `python tools/draft_iso.py NN` (several at once are fine). Whole book: `tools/build_all.py`.
- No commit or push without the author's word: a push to `main` publishes the site.
- Set `PYTHONIOENCODING=utf-8`.
