# Chapter 4 Review: Issues and Outstanding Work

> **File:** `chapters/05-multiple-networks.tex` (Chapter 4 — Multiple Weighted Networks)
> **Status:** Based on manuscript under review; mostly structurally complete, but has several prose issues, unresolved TODOs, and content deferred to future work.

---

## 1. Prose / Drafting Errors

### 1.1 Garbled sentence (line 741, `05-multiple-networks.tex`)
Current text:
> "…giving $\mMasym = \mMstar + \mH$, where $\mH$ is an asymmetric noise matrix with independent entries satisfying Assumption 4.2 and Eq. (4.5) **(under the weaker condition in a slightly weaker condition given in the appendix)**."

The phrase "under the weaker condition in a slightly weaker condition" is a broken edit — it appears the original and revised phrases were accidentally merged. Needs to be rewritten; likely should say something like "under a slightly weaker condition stated in the appendix."

### 1.2 Undefined symbol $N$ in SNR definition (§4.4.1, around line 596–597)
The text defines:
> "$\SNR_\beta = \sqrt{N}\min_{i \in \Istar, j \in \Istarcomp} |B^\star_{ij}|/\sigma$"

The variable $N$ appears here without being defined in this context. The preceding setup uses $|\calG_0|$ and $|\calG_1|$ for group sizes. It is unclear whether $N = |\calG_1|$, $N = |\calG_0| + |\calG_1|$, or something else. Needs explicit definition.

---

## 2. Unresolved TODO Comments

### 2.1 `model_selection.tex`, line 3 (§4.4.4, Sparsity Level Selection)
```latex
Assume without loss of generality that the set $\calU$ in Step 4.2 is $[n]$.
%TODO: we should be able to ref to elsewhere in the paper where we
%establish that this is actually wlog.
```
The wlog claim that $\calU = [n]$ in the model-selection subsection currently has no citation or cross-reference. This claim is established elsewhere (it follows from Assumption 4.5, No-Overlap, combined with the spectral initialization guarantee), but the in-text reference is missing. Either add a `\ref` to the relevant theorem/assumption or add a brief justification sentence.

---

## 3. Content Deferred to Future Work

These are explicitly flagged in the text as deferred. They are not errors, but each represents a gap that could be probed by examiners or reviewers.

| Location | Deferred Item |
|---|---|
| §4.4.3 Truncated SDP, `truncated-sdp.tex` line 16 | Huber-loss / other robust alternatives to the squared loss for heavy-tailed noise |
| §4.4.4 Sparsity Selection, `model_selection.tex` line 47 | Formal theoretical guarantees for the data-driven $m$-selection procedure (currently only a heuristic algorithm) |
| §4.4.4 Alternative Methods, line 714 | Full theoretical analysis of the regime where Group Lasso provably fails ("deferred to future work") |
| §4.4.2, `node-sparse/multiple-sdp.tex` line 34 | Truncation-based approach for multiple-observation SDP under heavy-tailed noise |
| §4.5 Experiments, `exp_mstar.tex` line 3 | Combining the debiased estimator $\mU\mPsihat$ with the spectral estimator to improve the leading constant |
| §4.5 Sensitivity, `varying_ratio_exp.tex` line 8 | Removing the $\deltastarmax/\deltastarmin$ dependence from the entrywise bound in Theorem 4.7 |
| §4.7 Discussion — Node-sparse structure | Extension to binary or count-valued networks requiring robust loss functions |
| §4.7 Discussion — Low-rank estimation | Open problem: whether coherence-free $\ell_{2,\infty}$ subspace estimation is possible from a single observation without extra copies |
| §4.7 Discussion — Node-sparse structure | Computational complexity barriers for node-sparse recovery; regime where Group Lasso fails |

---

## 4. Forward References That Generate LaTeX Warnings

These are **structurally fine** (they resolve correctly after two LaTeX passes), but they will appear as `??` during intermediate compilation and should be verified in the final built PDF.

| Reference (in main chapter text) | Defined in | Status |
|---|---|---|
| `\ref{rem:mle-snr}` (in `partial_recovery_exp.tex`, `trunc_sdp_exp.tex`) | `appendix-networks.tex` → `node-sparse/support_minimax.tex`, line 450 | Forward ref to appendix; resolves correctly with `\labelcopy` bridge |
| `\ref{thm:ch4:support:minimax}` (line 915) | `appendix-networks.tex`, §C.5 | Forward ref to appendix; fine |

> **Note:** `rem:mle-snr` does **not** appear in the `\labelcopy` bridge table in `thesis.tex` because it is defined directly in the included appendix file (not renamed). This is correct behavior, but double-check it resolves after a full compile.

---

## 5. Notation / Consistency Issues

### 5.1 Post-restriction coherence $\bar{\mu}$ (§4.5, line 746)
The symbol $\bar{\mu}$ is introduced informally inline:
> "we write $\mub = (n/r)\|\mUstar\|_{2,\infty}^2$ for the post-restriction coherence parameter."

This is never given a formal `\begin{definition}` box, unlike the original coherence $\mu$ (Definition 4.3). Given that $\bar{\mu}$ plays a central role in Theorems 4.6 and 4.7, it should either get its own definition box or the informal introduction should be made more prominent.

### 5.2 Condition number $\kappa = O(1)$ scope
The chapter fixes $\kappa = O(1)$ (line 254) throughout, but this is a strong restriction that is not highlighted in the Overview (§4.1). Since the single-observation spectral bound (Eq. 4.7) and the SDP threshold both depend on $\kappa$ in a non-trivial way, at least one sentence in the Overview should flag this standing assumption.

### 5.3 `$\mut r^{3/2}$` conditions differ between theorems
- Theorem 4.4 (single-obs SDP): `$\mut r^{3/2} \leq cn\beta^2/\sigma^2$`
- Theorem 4.6 (truncated SDP): `$\mut r^{3/2} = O(\sqrt{n})$`

These are different conditions. The second is strictly a size condition on $\mut r^{3/2}$ regardless of $\beta$, while the first couples the coherence to the signal strength. A reader may wonder whether the truncated SDP result is stronger or weaker for a given $(\beta, \mu)$. A remark clarifying the relationship between these conditions would help.

---

## 6. Potential Logical / Presentation Gaps

### 6.1 No-Overlap Assumption (Assumption 4.5) is not empirically checkable
The chapter requires $\Istar \subseteq \calUstar$ (the node support must lie in the low-coherence rows of $\mUstar$). While the motivation is clear ("prevents confusing $\mBstar_s$ with the high-coherence part of $\mMstar$"), this assumption is stated in terms of the *unknown* $\mUstar$. In practice one can only check it against the *estimated* $\mUz$. The chapter never discusses how or whether this can be verified, or what happens empirically when it fails. At least a brief remark would pre-empt questions.

### 6.2 Figure caption for the low-coherence row selection experiment (§4.6.3)
The caption in `step_2_effect.tex` reads:
> "False negative rate of $\Istar$ **without** Step 4.2 in Algorithm 4.1, across different coherence levels $\mu$."

The section heading is "Effect of Low-Coherence Row Selection" and the text motivates the step, but the figure shows *failure* when the step is absent. The caption is technically correct but could more naturally say "without performing the low-coherence row selection step" and the opening paragraph of the subsection could more explicitly say "we demonstrate necessity by showing failure without it."

### 6.3 Group Lasso performance claim in §4.4.4
The text states the group Lasso "can provably fail in certain signal regimes" but immediately defers details to future work. Given this is the only comparison method studied empirically, this claim will likely be questioned. Even a brief informal sketch of why it fails (e.g., the $\ell_1$-ball geometry argument) would strengthen the section.

### 6.4 Experiment §4.6.1 (Computational Setup, `experiment_details.tex`)
The section mentions using MOSEK and CHTC infrastructure and solving the relaxed SDP (Eq. 4.10 from experiment_details). However, the main text defines the SDP as Eq. (4.8) which has $\Theta(n^2)$ inequality constraints, while `experiment_details.tex` silently replaces it with the constraint-reduced form (equality constraints only). This substitution and its theoretical justification (Barvinok–Pataki rank bound) are only described in the computational setup section. The main SDP section (§4.4.1) should at minimum cross-reference the computational section to make this choice visible.

---

## 7. Appendix Coverage Check

The appendix (`appendix-networks.tex`) includes:
- § Proof of Theorem 4.1 (spectral initialization) ✓ via `localized.tex`
- § Proofs for SDP (Theorems 4.4, 4.5) ✓ via `sdp_structured_lemmas.tex`, `sdp-proof-homo.tex`, etc.
- § Proofs of Theorems `thm:tauhat` and `thm:trunc:sdp` (Truncated SDP) ✓ via `sdp-truncated.tex`
- § LSE Support Recovery ✓ via `mle-tech.tex`
- § Proof of Theorem 4.6 ($\ell_{2,\infty}$ eigenspace) ✓ via `improved_common_structure.tex`
- § Proof of Theorem 4.7 (entrywise estimation) ✓ via `improved_entrywise.tex`
- § Linear Form of Eigenvectors ✓ via `common-linearform.tex`
- § Minimax Lower Bounds for Support Recovery ✓ → defines `rem:mle-snr`
- § Minimax Lower Bounds for Common-Structure Estimation ✓ → defines `thm:ch4:entrywise:minimax`
- § Technical Results from Chapter 3 ✓ via `improved_technical.tex`
- § Auxiliary Lemmas ✓ via `auxiliary.tex`

**No obvious missing appendix sections.** All proofs referenced from the main chapter appear to be included.

---

## 8. Summary of Priority Actions

| Priority | Item | Location |
|---|---|---|
| **High** | Fix garbled prose: "under the weaker condition in a slightly weaker condition" | `05-multiple-networks.tex`, line 741 |
| **High** | Define $N$ in the SNR formula before using it | §4.4.1, around line 596 |
| **Medium** | Resolve TODO: add cross-reference for the wlog claim $\calU = [n]$ | `model_selection.tex`, line 3 |
| **Medium** | Add Definition box or more prominent intro for post-restriction coherence $\bar{\mu}$ | §4.5, line 746 |
| **Medium** | Add remark on No-Overlap Assumption verifiability in practice | §4.3 / §4.2.3 |
| **Medium** | Cross-reference the relaxed SDP from §4.6.1 back to §4.4.1 | §4.4.1 and `experiment_details.tex` |
| **Low** | Add brief sketch of why Group Lasso fails in the stated regime | §4.4.4 |
| **Low** | Reconcile different `$\mut r^{3/2}$` conditions in Theorems 4.4 vs truncated SDP | §4.4.1 and §4.4.3 |
| **Low** | Flag $\kappa = O(1)$ assumption in the Overview | §4.1 |
| **Low** | Clarify the §4.6.3 figure caption to say "demonstrating necessity" | `step_2_effect.tex`, line 44 |

---

## 9. What Looks Good

- The overall narrative arc (spectral init → support recovery → debiased refinement) is clearly articulated and well-motivated.
- The label bridge system in `thesis.tex` is comprehensive and covers all the paper-style `\ref{}` calls in the included proof files.
- All appendix sections appear to be present and sourced from the paper's technical files.
- Numerical experiments are well-organized, cover all main theorems, and include both table and figure formats.
- The Discussion (§4.7) appropriately flags open problems and provides a clean bridge to Chapter 5.
- The chapter preface correctly identifies this as joint work under review.
