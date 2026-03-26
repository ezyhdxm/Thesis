# Page-Cut Analysis: Getting Under 220 Pages

> **Current estimate:** ~245 arabic pages (bibliography starts p. 229; ~16 more pages of
> single-spaced references ≈ 245 total arabic). The front matter runs to p. xvii (17 roman
> pages), giving a total of roughly **262 pages** if the university counts both.
> **Target deficit:** approximately **25 arabic pages** need to go.

All page numbers come from `thesis.toc` as compiled on 2026-03-26.

---

## Summary of Recommended Cuts

| Cut | Saves (pages) | Difficulty |
|-----|:---:|:---:|
| [C.1] Remove §C.10 (Technical Results from Ch3), cite instead | ~2 | Easy |
| [C.2] Merge §C.11 Auxiliary Lemmas into earlier sections | ~2 | Easy |
| [C.3] Condense §C.8 Minimax Lower Bounds for Support Recovery | ~7 | Moderate |
| [C.4] Condense §C.9 Minimax Lower Bounds for Common Structure | ~4 | Moderate |
| [C.5] Shorten §C.7 Linear Form of Eigenvectors | ~3 | Moderate |
| [C.6] Compress §C.3 Truncated SDP proof (cut redundant lemmas) | ~2 | Moderate |
| [D.1] Compress App. D §D.4 Bayesian Posterior Computation | ~2 | Easy |
| [D.2] Compress App. D §D.6.3 Orthogonal Subspace Ablation detail | ~2 | Easy |
| [D.3] Remove App. D §D.3 OLS Probe Variance Decomposition | ~1 | Easy |
| [I.1] Trim Introduction §1.2 Literature Background | ~1 | Easy |
| [I.2] Merge Ch3 §3.6 into §3.8 Conclusion | ~1 | Easy |
| **Total** | **~27** | |

---

## Where We Are Now: Chapter-by-Chapter Breakdown

```
Front matter                    pages i–xvii       (17 roman pages)
Chapter 1  Introduction         pages   1–11       11 pages
Chapter 2  NeurIPS              pages  12–27       16 pages
Chapter 3  AISTATS              pages  28–46       19 pages
Chapter 4  Networks             pages  47–75       29 pages
Chapter 5  Task Vectors         pages  76–94       19 pages
Chapter 6  Conclusion           page   95           1 page
Appendix A (Ch2 proofs)         pages  96–99        4 pages  ← sketches only
Appendix B (Ch3 proofs)         pages 100–102       3 pages  ← sketches only
Appendix C (Ch4 proofs)         pages 103–212     110 pages
  C.1  Spectral init            103–106             4 pages
  C.2  SDP support              107–134            28 pages
  C.3  Truncated SDP            135–145            11 pages
  C.4  LSE support              146–150             5 pages
  C.5  Eigenspace estimate      151–160            10 pages
  C.6  Entrywise estimate       161–163             3 pages
  C.7  Linear Form              164–175            12 pages
  C.8  Minimax (support)        176–194            19 pages
  C.9  Minimax (common)         195–204            10 pages
  C.10 Technical from Ch3       205–206             2 pages
  C.11 Auxiliary Lemmas         207–212             6 pages
Appendix D (Ch5 supplementary) pages 213–228      16 pages
  D.1  Task vector computation  213–215             3 pages
  D.2  Additive separability    216–217             2 pages
  D.3  OLS probe decomposition  218                 1 page
  D.4  Bayesian posterior       219–222             4 pages
  D.5  Dyck prefix memorization 222                 1 page
  D.6  Two inference modes      223–226             4 pages
  D.7  Experiment details       227–228             2 pages
Bibliography                   pages 229–~245     ~16 pages
```

---

## Detailed Cut Recommendations

### [C.1] Remove §C.10 — Technical Results Reproduced from Chapter 3
**Pages to save: ~2** | File: `appendix-networks.tex`, §C.10 (pp. 205–206)

Section C.10 explicitly says it reproduces results "for convenience" from Chapter 3's AISTATS
paper. These lemmas appear in Appendix B (pp. 100–102) and are cited in the main body.
Simply remove the section and replace the cross-references inside the Chapter 4 proofs with
`\ref{...}` pointers into Appendix B. The material does not disappear; it was never unique to
Appendix C.

> **Action:** Delete the `\section{Technical Results Reproduced from Chapter~3}` block and
> the `\input{MultipleWeightedNetworks/technical/improved_technical}` call. Update any
> internal proof cross-references to point to the corresponding results in Appendix B.

---

### [C.2] Merge §C.11 Auxiliary Lemmas into the sections that use them
**Pages to save: ~2** | File: `appendix-networks.tex`, §C.11 (pp. 207–212)

The six pages of concentration inequalities and linear algebra lemmas in §C.11 are standard
results (Bernstein, Davis–Kahan variants, etc.) that are each invoked in at most one or two
proof sections. Instead of a freestanding section, move each lemma immediately before the first
proof that invokes it (as a `\begin{lemma}...\end{lemma}` block inside the relevant subsection
of §C.2 or §C.5). Alternatively, replace several of the most standard ones (e.g., sub-Gaussian
tail bounds, Weyl's inequality) with a one-line citation to a textbook or to the Bernstein
inequality in the Chapter 3 appendix.

> **Action:** Audit which lemmas in `auxiliary.tex` are genuinely specific to this paper and
> which can be replaced with a citation to `vershynin2018` or similar. Move remaining ones
> into the first proof section that uses each, and delete the standalone §C.11 heading.

---

### [C.3] Condense §C.8 — Minimax Lower Bounds for Support Recovery
**Pages to save: ~7** | File: `appendix-networks.tex` → `node-sparse/support_minimax.tex`,
`technical/sdp-minimax.tex`, `technical/minimax-tech.tex` (pp. 176–194)

This is the largest cut opportunity in the appendix. At 19 pages, this is longer than the
entire Chapter 3 main text. The lower bound proof follows the standard two-point or Fano
argument: construct a pair (or family) of hard instances, compute the KL divergence, and apply
Le Cam's or Fano's lemma. The technical weight is in the KL computation, not in the framework.

Suggested strategy:
1. **State the lower bound theorem prominently** (it's already in `appendix-networks.tex` as
   `thm:ch4:support:minimax`) and keep the formal statement.
2. **Condense to proof sketch** with the key instance construction, a one- or two-line KL
   computation, and a pointer to the full arXiv proof. The minimax lower bound is a published
   result; a detailed sketch suffices for the thesis record.
3. The three input files (`support_minimax.tex`, `sdp-minimax.tex`, `minimax-tech.tex`) likely
   carry overlapping lemma statements and shared boilerplate. Unifying them into one tight
   section can cut 4–5 pages of repeated setup.

> **Action:** Replace the three `\input{...}` calls with a single condensed proof section of
> ~12 pages (from 19). Keep the theorem statement, the instance construction, and the
> KL/Fano argument in full; elide or cite the duplicated technical lemmas.

---

### [C.4] Condense §C.9 — Minimax Lower Bounds for Common-Structure Estimation
**Pages to save: ~4** | Files: `technical/common-minimax.tex`, `technical/linform-minimax.tex`
(pp. 195–204)

Same genre as §C.8. The 10-page lower bound for entrywise estimation of the common structure
follows the Gaussian location model construction. The key calculation (showing the $\mu$-scaling
in the lower bound matches the upper bound in Theorem 4.7) is concentrated in 2–3 pages of the
full proof. The rest is standard Fano / two-point setup that can be compressed.

> **Action:** Reduce to ~6 pages. Keep the theorem statement (`thm:ch4:entrywise:minimax`,
> already stated as a display in `appendix-networks.tex`), the instance construction, and the
> KL computation. Compress `linform-minimax.tex` substantially; many of those lemmas are
> parallel to §C.8 and can be cited rather than reproved.

---

### [C.5] Shorten §C.7 — Linear Form of Eigenvectors
**Pages to save: ~3** | File: `technical/common-linearform.tex` (pp. 164–175)

This 12-page section develops the linear-form representation
$\vu_j^\top \mMstar \vu_k \approx \lambda^\star_k \vu_j^\top \hat\vu_k$ needed inside the
eigenspace and entrywise estimation proofs (§§C.5–C.6). It is the most internally
self-contained section of Appendix C and the results are invoked specifically in the
Chapter 4 proofs rather than being standalone contributions.

The reduction can come from two places:
- The opening "setup" material in `common-linearform.tex` partially overlaps with the model
  setup already given in §C.5. Removing this duplication saves 1–2 pages.
- Several intermediate lemmas in this section are applications of the heteroscedastic
  concentration result from Chapter 3 (the very results reproduced in §C.10, see cut [C.1]).
  With [C.1] implemented, those can be stated as corollaries with one-sentence proofs, saving
  another 1–2 pages.

> **Action:** Trim `common-linearform.tex` to remove duplicated setup and make the Ch3-derived
> sub-lemmas into corollaries with one-sentence proofs citing Appendix B.

---

### [C.6] Trim §C.3 — Truncated SDP Proofs
**Pages to save: ~2** | File: `technical/sdp-truncated.tex` (pp. 135–145)

The 11-page truncated-SDP proof closely parallels §C.2 (the standard SDP proof). Much of the
argument is "by the same argument as in the proof of Theorem C.X, it suffices to show..."
passages that could be stated in one sentence rather than restated in full. Identify the
paragraphs that are verbatim or near-verbatim repetitions of §C.2 arguments and replace them
with explicit back-references.

> **Action:** Audit `sdp-truncated.tex` for paragraphs that duplicate §C.2 logic. Replace
> with cross-references of the form "The argument from Step X of the proof of
> Theorem~\ref{thm:ch4:sdp:single} applies verbatim here; we have additionally..." Aim to
> reduce from 11 pages to ~9.

---

### [D.1] Compress §D.4 — Bayesian Posterior Computation
**Pages to save: ~2** | File: `representation_geometry_two_modes/Appendix/posterior_computation.tex`
(App. D §D.4, pp. 219–222)

This section gives the explicit posterior formulas for all four experiments (E1–E4) plus
implementation notes. The repeated four-paragraph pattern (generative model, posterior,
implementation) is more detailed than necessary. The biased-dice (E1) and linear-regression
(E2) posteriors are standard conjugate formulas. They can be stated in a single display
equation each rather than prose paragraphs. The Markov chain case (E3) is the non-trivial one
and can keep its current treatment.

> **Action:** Compress D.4.1 (biased dice) and D.4.2 (linear regression) each to a single
> paragraph + display equation; fold D.4.5 (Implementation notes) into D.7 (Experiment
> Details). This reduces D.4 from 4 pages to ~2.

---

### [D.2] Compress §D.6.3 — Orthogonal Subspace Ablation Implementation Details
**Pages to save: ~2** | File: `representation_geometry_two_modes/Appendix/ortho_intervene.tex`
(App. D §D.6.3, pp. 224–227)

The five-step description (token-conditioned data collection → ANOVA decomposition →
protected subspace construction → direction optimization → evaluation) is currently written
as a bulleted step-by-step recipe. At 4 pages it is longer than the corresponding main-text
result section (§5.5, ~1 page). The ANOVA step and the protected subspace construction are
the technically interesting parts; the rest is engineering boilerplate that can be summarized
in two or three sentences each.

> **Action:** Reduce steps 1, 4, and 5 to brief prose. Keep step 3 (protected subspace
> construction) and the hyperparameter table in full. Target ~2 pages instead of 4.

---

### [D.3] Remove §D.3 — OLS Probe Variance Decomposition for Experiment E3
**Pages to save: ~1** | File: `representation_geometry_two_modes/Appendix/id_ood_loss.tex`
(App. D §D.3, p. 218)

This single-page section reports marginal and partial $R^2$ values from an OLS probe for
Experiment E3. The finding ("OLS probe $R^2$ is high for major-task sequences") is entirely
consistent with the main-text message and adds no qualitatively new information beyond what
Figures D.1–D.3 already show. It is not cross-referenced from the main text in a way that
would leave a dangling pointer.

> **Action:** Delete §D.3. Move the key $R^2$ numbers into a parenthetical in the main text
> of §5.3 or §5.4 if they are needed at all.

---

### [I.1] Trim Introduction §1.2 — Literature Background
**Pages to save: ~1** | File: `chapters/01-introduction.tex`, §1.2 (pp. 5–7)

The three literature subsections (§§1.2.1–1.2.3) each run to a full page. §1.2.1 (linear
embeddings) covers ground that is re-covered in the chapter-specific introductions of Chapters
2 and 3. §1.2.3 (learned representations) overlaps substantially with the preamble of Chapter
5. Trim each subsection by about one-third (remove one or two citation clusters that are
duplicated in the chapter intros) and reduce the total from ~2.5 pages to ~1.5 pages.

> **Action:** Cut the final paragraph of §1.2.1 (the "approximate sparsity" paragraph, which
> is re-stated in the Chapter 2 intro), and tighten §1.2.3 by merging it with the "Goals and
> Contributions" bullet for Chapter 5 in §1.3.

---

### [I.2] Merge Chapter 3 §3.6 into the Conclusion §3.8
**Pages to save: ~1** | File: `chapters/04-aistats-paper.tex`, §3.6 (pp. 41–42)

Section 3.6 ("Coherence as Barrier Versus Artifact") is a ~2-page discursive discussion with
no theorem, lemma, algorithm, or figure. The `ch3-review.md` file already flagged this:
"At five paragraphs it is the longest section of the chapter aside from the introduction.
Consider either labeling it as a Discussion subsection or merging it with the conclusion."
Following that advice and folding it into §3.8 (Conclusion, currently ~1 page) would remove
the standalone section heading and reduce the conceptual-discussion overhead.

> **Action:** Delete the `\section{Coherence as Barrier Versus Artifact}` heading. Move the
> two most essential paragraphs into §3.8 (Conclusion) and cut the rest. The coherence
> dichotomy is already stated formally as a remark elsewhere in the chapter.

---

## Things NOT to Cut

The following sections may look like targets but should be left alone:

- **Appendix A (4 pages) and Appendix B (3 pages)**: These are *already* proof sketches and
  per `ch2-review.md` and `ch3-review.md` they actually need to be expanded into full proofs
  before the defense. Do not cut them further.

- **§C.2 SDP Support Recovery (28 pages)**: This is the core technical contribution of Chapter
  4. The length is driven by the genuinely difficult duality argument for the SDP, which must
  be spelled out. Cutting here risks removing the mathematical substance of the chapter.

- **§C.5 Eigenspace Estimate (10 pages)**: Another core result. The leave-one-out argument
  here is the main technical novelty and needs to remain complete.

- **Chapter 5 §D.2 Additive Separability (2 pages)**: A non-trivial structural result that
  justifies the entire task-vector construction; it is not boilerplate.

- **Chapter 4 main text experiments (§4.6, pp. 65–72)**: Moving experiments to appendix would
  move pages but not reduce them. The experiments are already well-organized and some are
  directly cited by the theorems.

- **Chapter 6 Conclusion (1 page)**: Clearly needs to be *longer*, not shorter. It is
  currently a stub.

---

## Formatting Checks Worth Running First

Before implementing prose cuts, check whether any easy formatting wins exist:

1. **List of Tables and List of Figures (pp. ix–xi, xi–xvii ≈ 8 roman pages):** If the
   university allows it, suppressing `\listoftables` (the tables list is sparse — check how
   many actual tables exist) could save 2–3 roman pages, which may count toward the limit.

2. **Dedication page (currently placeholder text):** Remove or finalize the placeholder
   `\DedicationText` (currently says "Optional dedication text goes here. Delete this page if
   you do not want a dedication.") — this saves 1 roman page if deleted.

3. **`\doublespacing` with math-heavy chapters:** The double-spacing requirement inflates page
   count significantly. Verify the graduate school actually requires double-spacing of
   *appendices*; many programs allow single-spacing in appendices. If so, switching Appendices
   A–D to `\singlespacing` (matching the bibliography) could save 40–50% of their page count
   (~30 pages). This would be the single biggest win but requires checking UW–Madison ETD
   formatting rules.

4. **Macro bridge in `appendix-networks.tex` (pp. 1–182 of that file):** The 182-line macro
   block at the top of the appendix does not produce any typeset output. No action needed, but
   confirming it compiles without errors is worth doing before the defense.
