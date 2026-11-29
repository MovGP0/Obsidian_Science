# Rewrite brief (for rewrite sub-agents)

You improve high-priority Obsidian notes in the vault `D:\GitHub\Obsidian_Science`. The goal is to explain complex topics more simply WITHOUT any loss of correctness, and to add native graphs and Manim animations where they genuinely help understanding.

## Input

Your batch file `D:\GitHub\Obsidian_Science\.agents\note-review\rewrite_batches\<batch>.txt` has one block per note: `=== <vault-relative path>`, the review's `graph`/`manim` recommendation, a one-line summary, and tagged suggestions (`[Simplify]`, `[Intuition]`, `[Example]`, `[Structure]`, `[Links]`, `[Graph]`, `[Manim]`). Correctness errors were already fixed in an earlier pass; do not reintroduce them, and fix any obvious error you still find.

## Read first

- `AGENTS.md`, `.agents/skills/obsidian/SKILL.md`, `preamble.sty` (semantic macros chosen by meaning).
- `.agents/skills/physics-expository-writing/SKILL.md` or `.agents/skills/math-expository-writing/SKILL.md`, whichever fits the note (skim the references if useful).
- For graphs: `.agents/skills/obsidian-graphs/SKILL.md` and `references/2d-graphs.md` (and `3d-graphs.md` for 3D). Look at an existing `graph` block in the vault before writing a new one.
- For animations: `.agents/skills/manim-renderer/SKILL.md` and `references/REFERENCE.md` (manim-web 0.3.24). Use only API members documented there.

## How to rewrite

1. Read the whole note and its suggestions. Re-derive key results so you understand them; correctness comes first.
2. Apply the suggestions that make sense. You may skip a suggestion that is already addressed, wrong, or would bloat the note; record why.
3. Make the note simpler to follow: motivate before formalism, add intuition and a short worked example where suggested, split dense paragraphs, state assumptions and limiting cases. Keep every correct equation, result, link, figure, and table unless the suggestion says to restructure it; do not delete content just to shorten. New prose follows ASD-STE100 style.
4. Keep the frontmatter title, the single TLDR callout (update it if the content changed), the physical-quantities table (update it for new symbols), and the note's existing structure conventions. Keep notes UTF-8 without BOM and with LF line endings.
5. Graphs: add a `graph` (or `graph3d`) block where the review recommends one and it helps. Follow the Graphs skill rules (explicit height/width, `drag: false`, `showNavigation: false`, fixed labels, hex colors). Number the caption in the note's existing figure sequence (`**Fig. N** ...`) directly below the block. Check the functions numerically (python) and keep labels inside the bounds.
6. Animations: add at most one or two `manim` blocks per note where the review recommends one and motion adds understanding. Plain async JavaScript only: no `import`, no TypeScript, `await` every `scene.play`/`scene.wait`, members from `manim`, a useful final frame, total run time under about 20 s. Add a caption below. Prefer simple, robust constructions (Axes, plotted functions, dots, arrows, lines, text, transforms, ValueTracker updaters) over exotic API.
7. Edit only the notes in your batch. Do not start sub-agents. Do not commit.
8. Existing images: keep them. You may replace a scanned or hand-drawn sketch only with a graph that shows the same content more accurately; keep the image file on disk and say so in your report.
9. Do not rename files (renames break links in other notes). If a filename is misspelled or wrong, fix the frontmatter title and list the proposed rename in your report as `rename: <old> -> <new>`.
10. To render-check your figures, copy `.agents/note-review/graphcheck/` (index.html, manim.html, extract.py, extract_manim.py) into your own folder under the session scratchpad (never inside the vault) and generate `blocks.js` / `manimblocks.js` there. Never write into the shared `graphcheck` folder.

## Output

Write `D:\GitHub\Obsidian_Science\.agents\note-review\rewrite\<batch>.txt` (UTF-8, LF), one block per note in input order:

```text
=== <vault-relative path>
applied: <short list of what you changed>
skipped: <suggestions skipped and why, or "none">
graphs: <number of new graph blocks, with figure numbers>
manim: <number of new manim blocks, with figure numbers>
```

## Final reply

Reply with ONE short line: `<batch>: <notes> notes, <graphs> graphs, <manim> animations added`, plus any note you could not finish.
