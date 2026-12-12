# Typesetting

CoPaper ships no venue template. The human supplies one, or names a venue and approves a download from its official site.

## Working with a template

1. Copy the whole template folder into `run/paper/`. Do not cherry-pick files.
2. Compile the template's own example before changing anything. If it does not compile, fix the toolchain first.
3. Never edit the style files (`.sty`, `.cls`, `.bst`). If a label or setting must change, redefine it in the paper's preamble.
4. Read the template's example paper for its rules: page limit and what counts toward it, citation style, caption placement, required sections (for example an impact or ethics statement), anonymity. Report these to the human in stage 3.
5. Keep the paper's numbers in a generated file (for example `numbers.tex` with one macro per number) written by the analysis script, and `\input` it. Do not type result numbers into the text.

## No template

Use a plain `article` class, single column, with `natbib` or `biblatex`. Say in the plan that no venue format was applied.

## Papers not in English

Most venue templates assume pdfLaTeX and Latin fonts. For Korean, Japanese, or Chinese text:

- Compile with XeLaTeX or LuaLaTeX.
- Load `fontspec` and set a font that covers the script (for example Noto Serif CJK / Noto Sans CJK). Check which fonts are installed with `fc-list` before choosing.
- With XeLaTeX, enable line breaking for the script, for example `\XeTeXlinebreaklocale "ko"` with `\XeTeXlinebreakskip = 0pt plus 1pt`.
- A full CJK package (`kotex`, `xeCJK`) is fine if installed; if it fails on a missing component, the `fontspec` route above is enough for body text.
- Translate fixed labels in the preamble, not in the style file: abstract title, "Figure", "Table", "Algorithm", "References".
- A macro followed directly by non-Latin text can swallow it as part of the name. Write `\macro{}` before the text.

## Checks before showing the draft

- Page count against the limit, counting what the template counts.
- Open every page as an image. Look for tables or figures running off the page, overfull lines, missing glyphs (boxes), and floats far from their first mention.
- Every table and figure is referenced in the text.
- Reference list: every entry is in `run/logs/citations.md` as verified.
- Compile log: no undefined references or citations.
