# Hao Yan Dissertation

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
