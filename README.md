# UW--Madison Statistics PhD Thesis Template

This is a UW--Madison Statistics PhD dissertation skeleton. It is set up to match the
Graduate School formatting rules and the Statistics PhD handbook items that matter
most during writing and final deposit.

## What Is Included

- `thesis.tex`: main document, title page, front matter, chapter structure, appendix,
  and bibliography.
- `chapters/`: dissertation-native chapter files and appendix placeholders.
- `references.bib`: sample BibTeX database.
- `Makefile`: simple `make` / `make clean` commands once `latexmk` is installed.

## Current Thesis Layout

The current skeleton is organized as a unified paper-based dissertation with these
main chapters:

- `chapters/01-introduction.tex`
- `chapters/02-preliminaries.tex`
- `chapters/03-neurips-paper.tex`
- `chapters/04-aistats-paper.tex`
- `chapters/05-multiple-networks.tex`
- `chapters/06-task-vectors.tex`
- `chapters/07-conclusion.tex`

Appendix placeholders are also included for the paper chapters.

## Key UW Rules Reflected Here

- `12pt` document class.
- `1in` margins on all sides.
- No page headers except page numbers.
- Page numbers in the upper-right corner.
- Preliminary pages use lowercase Roman numerals.
- Main text and appendices use Arabic numerals continuously.
- Main text is double-spaced.
- Bibliography is switched to single spacing.
- Title page follows the Graduate School wording and committee layout.

## Statistics-Specific Notes

- The Statistics PhD handbook states that the doctoral committee must have
  five members.
- The handbook also notes that you should contact the graduate coordinator at
  least three weeks before the final oral examination so the final oral paperwork
  can be processed.

## Before You Start Writing

Edit the metadata near the top of `thesis.tex`:

- `\ThesisTitle`
- `\AuthorName`
- `\DegreeYear`
- `\FinalOralDate`
- `\ProgramName`
- `\CommitteeMembers`

If you do not want a copyright page, delete that block from `thesis.tex`.

## Build

If you have a TeX distribution installed, one common build command is:

```bash
latexmk -pdf thesis.tex
```

or simply:

```bash
make
```

If `latexmk` is not installed, a simple fallback is:

```bash
pdflatex thesis.tex
bibtex thesis
pdflatex thesis.tex
pdflatex thesis.tex
```

On a Debian/Ubuntu system, the missing basics are usually installed with packages
such as `latexmk` and `texlive-latex-base`.

## Official Sources

- UW--Madison Graduate School doctoral formatting guide:
  <https://grad.wisc.edu/current-students/doctoral-guide/>
- UW--Madison Statistics PhD handbook:
  <https://stat.wisc.edu/wp-content/uploads/sites/870/2023/08/2023-2024-Statistics-PhD-Handbook.pdf>

## Source Paper Folders

The current paper source trees are kept intact and should be treated as source
material to adapt into the dissertation chapters:

- `neurips2024/`
- `aistats2025/`
- `MultipleWeightedNetworks/`

The in-progress transformer task-vector chapter currently exists only as a thesis
placeholder and can be replaced once that draft has a stable source tree.

## Likely Next Tweaks

- Merge bibliography entries from the paper folders into `references.bib`.
- Add your preferred theorem environments and macros.
- Begin replacing chapter placeholders with adapted paper content.
- Add or regenerate missing figure assets referenced by `aistats2025/` and
  `MultipleWeightedNetworks/`.
