# Dissertation

Working repository for my UW--Madison Statistics PhD dissertation:

**Latent Space Embedding: Fine-Grained Theory, Estimation, and Interpretation**

## Repository Layout

- `thesis.tex`: main dissertation file.
- `chapters/`: thesis-native chapter files and appendix placeholders.
- `references.bib`: shared bibliography for the whole dissertation.
- `neurips2024/`: source material for the first theory chapter.
- `aistats2025/`: source material for the second theory chapter.
- `MultipleWeightedNetworks/`: source material for the multiple-network chapter.
- `Makefile`: build helpers for compiling the thesis.

## Current Dissertation Structure

- Chapter 1: introduction and shared notation/setup.
- Chapter 2: coherence-free entrywise estimation of eigenvectors.
- Chapter 3: improved dependence on coherence in spectral estimation.
- Chapter 4: estimating multiple weighted networks.
- Chapter 5: empirical studies of task vectors in transformers.
- Chapter 6: conclusion and future work.

The appendices are currently kept as chapter-specific placeholders in `chapters/`.

## Progress Tracker

### Thesis Infrastructure

- [x] Set up the main dissertation shell in `thesis.tex`.
- [x] Add title page, committee metadata, front matter, and bibliography hooks.
- [x] Add build support through `Makefile`.
- [x] Set up a single global bibliography in `references.bib`.
- [x] Add a thesis-wide theorem environment layer.
- [x] Add a thesis-wide notation layer.
- [x] Move shared notation and setup into Chapter 1 instead of a standalone preliminaries chapter.
- [ ] Resolve the remaining front-matter `hyperref` page-anchor warning cleanly.
- [ ] Do a full compile pass after all real chapter content is imported.

### Chapter 1: Introduction

- [x] Draft the main introduction narrative.
- [x] Broaden the framing from networks to latent structure and embeddings more generally.
- [x] Distinguish linear and nonlinear embedding methods in the introduction.
- [x] Integrate the shared notation and setup section into Chapter 1.
- [ ] Revise the introduction after Chapters 2 to 5 are fully drafted.
- [ ] Tighten the chapter roadmap once the final chapter contents stabilize.

### Chapter 2: NeurIPS Paper Adaptation

- [ ] Replace the current placeholder in `chapters/03-neurips-paper.tex` with thesis-native content.
- [ ] Add a chapter preface explaining publication context and thesis-specific adaptation.
- [ ] Normalize notation to the thesis-wide macro layer.
- [ ] Normalize theorem, lemma, proposition, and proof environments.
- [ ] Review labels and cross-references for thesis-wide consistency.
- [ ] Check figure imports and appendix placement.

### Chapter 3: AISTATS Paper Adaptation

- [ ] Replace the current placeholder in `chapters/04-aistats-paper.tex` with thesis-native content.
- [ ] Add a chapter preface explaining publication context and thesis-specific adaptation.
- [ ] Normalize notation to the thesis-wide macro layer.
- [ ] Normalize theorem, lemma, proposition, and proof environments.
- [ ] Review labels and cross-references for thesis-wide consistency.
- [ ] Check figure imports and appendix placement.

### Chapter 4: Multiple Weighted Networks Adaptation

- [ ] Replace the current placeholder in `chapters/05-multiple-networks.tex` with thesis-native content.
- [ ] Add a chapter preface explaining publication context and thesis-specific adaptation.
- [ ] Normalize notation to the thesis-wide macro layer.
- [ ] Normalize theorem, lemma, proposition, and proof environments.
- [ ] Review labels and cross-references for thesis-wide consistency.
- [ ] Check figure imports, experiments, and appendix placement.

### Chapter 5: Task Vectors

- [ ] Replace the current placeholder in `chapters/06-task-vectors.tex` with the empirical chapter draft.
- [ ] Align the chapter framing with the introduction’s nonlinear embedding narrative.
- [ ] Decide which experiments, figures, and empirical summaries belong in the main text.
- [ ] Add appendix notes or supplementary material if needed.

### Chapter 6: Conclusion

- [ ] Replace the current placeholder in `chapters/07-conclusion.tex` with a full conclusion.
- [ ] Summarize the common latent-space perspective across all chapters.
- [ ] Add future directions connecting theory, estimation, and empirical interpretation.

### Appendices

- [ ] Populate `chapters/appendix-neurips.tex`.
- [ ] Populate `chapters/appendix-aistats.tex`.
- [ ] Populate `chapters/appendix-networks.tex`.
- [ ] Populate `chapters/appendix-task-vectors.tex`.
- [ ] Verify that appendix material is not duplicated unnecessarily from the main chapters.

### Final Dissertation Cleanup

- [ ] Finalize acknowledgments.
- [ ] Finalize abstract.
- [ ] Finalize dedication or remove it.
- [ ] Verify title page and committee information.
- [ ] Check bibliography formatting and citation coverage one last time.
- [ ] Check page numbering, table of contents, list of figures, and list of tables.
- [ ] Run a final full PDF build for deposit review.

## Build

Preferred:

```bash
make
```

Direct LaTeX build:

```bash
pdflatex thesis.tex
bibtex thesis
pdflatex thesis.tex
pdflatex thesis.tex
```

## Notes

- The dissertation uses a single global bibliography in `references.bib`.
- The thesis shell now includes a shared theorem/notation layer in `thesis.tex`.
- UW formatting notes and source links are kept in `FORMAT_NOTES.md`.
