# Chapter 3 Review: Items to Finish & Potential Issues

> **Source files:** `chapters/04-aistats-paper.tex`, `chapters/appendix-aistats.tex`
> **Thesis chapter:** Chapter 3 — "Improved Dependence on Coherence in Spectral Estimation" (AISTATS 2025)
> **Review date:** 2026-03-26

---

## 1. Incomplete / Missing Content

### 1.1 All appendix proofs are sketches, not full proofs
The appendix opens by explicitly calling itself "proof sketches and supporting arguments" and says "complete proofs appear in the supplementary material of the original paper." For a thesis, this is almost certainly insufficient. All six appendix sections need to be expanded into full proofs. Affected sections:

- **App. B.1** (Theorem 3.X moment bound) — 3-paragraph sketch; the "optimizing over $d$" step is mentioned but not carried out, so the calculation yielding Eq. (3.4) is opaque.
- **App. B.2** (Lemma unit vector decomp) — 3-sentence sketch.
- **App. B.3** (Theorem main concentration) — 4-line sketch; the union bound over $O(\log^2 n)$ pairs is stated without the bookkeeping.
- **App. B.4** (Mean bound / Remark) — 4-line sketch; the phrase "optimized over $d$" again elided.
- **App. B.5** (Lemma Catalan) — brief; the non-crossing perfect matching bijection with Catalan numbers is asserted without a combinatorial argument.
- **App. B.6** (Theorem eigenvector perturbation) — 4-line sketch; the balancing of $k_0$ is stated but the algebra is not shown.

### 1.2 Three appendix proof sections are entirely missing
The main text sends three results to the appendix, but no corresponding appendix section exists:

| Result | Main-text pointer | Status |
|--------|------------------|--------|
| Theorem~\ref{thm:ch3:symm} (symmetric noise) | line 469–470: "see Appendix~\ref{app:ch3}" | **no section in appendix** |
| Corollary~\ref{cor:ch3:eigenvalue} (eigenvalue bound) | line 619: "see Appendix~\ref{app:ch3}" | **no section in appendix** |
| Theorem~\ref{thm:ch3:rankr} (rank-$r$ extensions) | line 655: "see Appendix~\ref{app:ch3}" | **no section in appendix** |

### 1.3 "Lemma A.1" referenced in the main text does not exist
Remark~\ref{rem:ch3:mean} (line 419) says: *"Lemma~A.1 in Appendix~\ref{app:ch3} shows that $|\mathbb{E}\mathbf{x}^\top\mathbf{H}^k\mathbf{y}|$ is of smaller order…"* The appendix has a *section* titled "Mean Bound and Proof of Remark," not a numbered lemma. Either label it as a proper lemma in the appendix or fix the reference.

### 1.4 No numerical experiments for the eigenvector bound
Section 6 illustrates only Corollary~\ref{cor:ch3:eigenvalue} (eigenvalue error), but Theorem~\ref{thm:ch3:ev} (eigenvector perturbation) is the primary contribution stated in the abstract and overview. There are no simulations tracking $\ell_\infty$ or $\ell_{2,\infty}$ eigenvector error as a function of coherence, which weakens the empirical support for the chapter's main theorem.

---

## 2. Notation / Consistency Issues

### 2.1 Inconsistent proof descriptions for the unit vector decomposition
The main text (lines 358–366) defines dyadic buckets using the thresholds $2^{-j}$ (i.e., $\mathcal{B}_j = \{l : 2^{-j} < |x_l| \leq 2^{-(j-1)}\}$). The appendix (lines 29–33) instead uses thresholds $t_j = \|\mathbf{x}\|_2 / \sqrt{j}$. These are two different constructions — the bound $\|\mathbf{x}^{(j)}\|_\infty\sqrt{\|\mathbf{x}^{(j)}\|_0} = O(1)$ follows from different algebra in each. Pick one and be consistent between the main text and appendix proof.

### 2.2 Catalan number formula stated in two incompatible forms
Main text (line 494): $C_{k/2} = \binom{k}{k/2}/(k/2+1)$.
Appendix (line 74): $C_{k/2} = (k+2)^{-1}\binom{k+2}{k/2+1}$.
Both are valid (equivalent) formulas for the same number, but the discrepancy is confusing. Use one form throughout and note the equivalence if needed.

### 2.3 $k_0$ in Theorem~\ref{thm:ch3:rankr} is undefined
The rank-$r$ bound (Eq. 3.X) contains the expression $(\sigma\sqrt{n}\log^{3/2}n / |\lambda^\star_l|)^{k_0}$, reusing the scalar $k_0$ defined in Eq. (3.11). But $k_0$ depends on $\mu_0$ and $\|\mathbf{a}\|_\infty$ (the query vector), and there is no query vector in the rank-$r$ setting — the bound is on the $\ell_{2,\infty}$ norm over all rows. Either redefine $k_0$ explicitly for the rank-$r$ case, or clarify which value of $\|\mathbf{a}\|_\infty$ it refers to (presumably the worst-case row).

### 2.4 Two different "coherence-free" conditions are conflated
Theorem~\ref{thm:ch3:main} (line 383) requires $L \leq c_0 \sigma\sqrt{n/\log^3 n}$ as a hypothesis of the theorem. But the "coherence-free" dichotomy discussed throughout uses the weaker condition $L = \widetilde{O}(\sigma)$. These are very different: $\sigma\sqrt{n/\log^3 n}$ is $\gg \sigma$ for all $n$. The overview and Section 5 should make explicit that the theorem's assumption is the condition for the concentration bound to hold at all, while $L = \widetilde{O}(\sigma)$ is the additional condition under which the $L$-term is dominated and coherence vanishes.

### 2.5 LaTeX typo on line 707
`$\|\mH\|_{j\cdot}\|$` has a mismatched closing `\|`. Should be `$\|\mathbf{H}_{j\cdot}\|$` (the norm of the $j$-th row of $\mathbf{H}$) or `$\|\mathbf{H}\|_{j\cdot}$` depending on intended meaning.

### 2.6 Local `\newcommand` vs. `\providecommand` for `\mA` and `\mP`
Lines 4–5 use `\newcommand{\mA}` and `\newcommand{\mP}` (hard definitions). If any later chapter (e.g., Chapter 4 on multiple networks) also defines `\mA` for adjacency matrices, this will cause a compile error. Consider switching to `\providecommand` or defining them in the preamble, consistent with how other matrix macros are handled.

---

## 3. Logical / Mathematical Gaps

### 3.1 "Leading eigenvector" of a non-symmetric matrix is undefined
The model is $\mathbf{M} = \mathbf{M}^\star + \mathbf{H}$ where $\mathbf{M}^\star$ is symmetric but $\mathbf{H}$ is asymmetric (Section 2.1), making $\mathbf{M}$ non-symmetric. For non-symmetric matrices, "the leading eigenvector $\mathbf{u}$" is ambiguous: left and right eigenvectors differ, and eigenvalues can be complex. The Neumann expansion in Theorem~\ref{thm:ch3:neumann} (Eq. 3.9) is stated for "the leading eigenvector $\mathbf{u}$ of $\mathbf{M}$" without specifying whether this is a left or right eigenvector, a leading singular vector, or the eigenvector of the symmetrized $(\mathbf{M}+\mathbf{M}^\top)/2$. This needs to be clarified before the entire application section can be trusted.

### 3.2 $k_0$ formula blows up when $L \approx \sigma$
The denominator of $k_0$ (Eq. 3.11) is $2\log(\sigma/L) + \log n - 3\log\log n$. When $L \geq \sigma/\text{poly}(n)$ but the theorem requires $L \leq c_0\sigma\sqrt{n/\log^3 n}$, the log-ratio $\log(\sigma/L)$ can be as small as $O(\log\log n) - O(\log n)/2$, making the denominator $O(\log n)$, which is fine. But if $L = \sigma$ exactly, the denominator is $\log n - 3\log\log n \to \infty$, giving $k_0 = O(1)$. The formula is technically well-defined whenever $L < \sigma\sqrt{n/\log^3 n}$ (so the theorem's condition), but this should be made explicit and the case $L \geq \sigma$ (which the theorem does not cover) flagged clearly.

### 3.3 Eigenvalue identity in Corollary 3.1 is non-standard and unproven
Line 617–619: "The corollary follows by taking $\mathbf{a} = \mathbf{u}^\star$ and using the identity $|\lambda - \lambda^\star| = |\lambda^\star||(\mathbf{u}^\star)^\top(\mathbf{u} - ((\mathbf{u}^\star)^\top\mathbf{u}/(\lambda/\lambda^\star))\mathbf{u}^\star)|$." This identity is not standard and its derivation is not given (the corresponding appendix section is missing; see §1.2 above). It should be proved or at minimum derived in a remark — the formula structure requires showing that the residual term in the Neumann expansion evaluated at $\mathbf{a} = \mathbf{u}^\star$ recovers the eigenvalue error.

### 3.4 "Coherence-free" eigenvalue bound requires a non-trivial calculation
When $L = \widetilde{O}(\sigma)$, Corollary 3.1 is claimed to give $|\lambda - \lambda^\star| \lesssim \sigma\log^5 n$ (Eq. 3.14). Taking $\mathbf{a} = \mathbf{u}^\star$ in Theorem~\ref{thm:ch3:ev}, the $L$-term is $L\|\mathbf{u}^\star\|_\infty\mu_0^{1/2}\log^3 n / |\lambda^\star|= L\mu_0/(\sqrt{n}|\lambda^\star|)\log^3 n$. For this to be $\lesssim \sigma\log^5 n / |\lambda^\star|$ (the $\sigma$-term) requires $L\mu_0/\sqrt{n} \lesssim \sigma\log^2 n$, i.e., $L \lesssim \sigma\sqrt{n}\log^2 n / \mu_0$. This is satisfied when $L = \widetilde{O}(\sigma)$ and $\mu_0 \leq \sqrt{n}$, but for very high coherence $\mu_0 = \Theta(n)$, the condition $L = \widetilde{O}(\sigma)$ alone does not suffice to kill the $L$-term. The simplification to "coherence-free" in the high-$\mu_0$ regime needs a careful argument (or the bound is not in fact $\mu_0$-free when $\mu_0 = \Theta(n)$ and $L \sim \sigma$).

### 3.5 Symmetry assumption (Condition 4) violated by the Bernoulli network example — not flagged
Section 6.2 (matrix completion) correctly notes the symmetry violation on lines 771–773. But Section 6.3 (sparse network) uses $A_{ij} \sim \mathrm{Bernoulli}(P_{ij})$, so $H_{ij} = A_{ij} - P_{ij}$ takes values in $\{-P_{ij}, 1-P_{ij}\}$, which is symmetric about zero only if $P_{ij} = 1/2$. For general $P_{ij}$, Condition (4) is violated. The text never flags this; the symmetry violation in the network experiment should be acknowledged in the same way as it is for matrix completion.

### 3.6 Convergence of the Neumann series not explicitly justified
Theorem~\ref{thm:ch3:neumann} (line 276) requires $\|\mathbf{H}\| \leq |\lambda|$. The signal strength Eq. (3.10) ensures $\|\mathbf{H}\| \leq |\lambda^\star|/2$ with high probability (via Lemma~\ref{lem:ch3:spectral-norm}), but $\lambda \neq \lambda^\star$. A one-line argument showing $|\lambda| \geq |\lambda^\star|/2$ on the same high-probability event (via Weyl) would close this gap, currently left implicit.

---

## 4. Structural / Writing Issues

### 4.1 Matrix completion experiment uses $\lambda^\star = 1$, which may not satisfy the signal-strength condition
Section 6.2 sets $\lambda^\star = 1$ and $p = \mu_0^2\log n/n$. The theorem's signal strength condition (Eq. 3.10) requires $|\lambda^\star| \geq C_1\max\{\sigma\sqrt{n\log^3 n}, L\log^3 n\}$. For matrix completion $\sigma = \lambda^\star\mu_0/(n\sqrt{p}) = \mu_0^{-1/2}\log^{-1/2}n$, so $\sigma\sqrt{n\log^3 n} = \sqrt{n}\mu_0^{-1/2}\log n$ — which grows with $n$ while $\lambda^\star = 1$. The experiment appears to be in a regime where the theorem's assumptions are not met. Either choose $\lambda^\star$ to scale appropriately or explain how the experiment is still meaningful as an illustration.

### 4.2 Claimed rate $|\lambda - \lambda^\star| \lesssim n^{-1/2}$ for matrix completion is not derived
Lines 763–765 state "The bound in Eq. (3.13) predicts $|\lambda - \lambda^\star| \lesssim n^{-1/2}$, coherence-free." The simplification from the general bound in Corollary 3.1 to the rate $n^{-1/2}$ requires plugging in the matrix completion parameters. This calculation is never shown; add it in the text or a footnote.

### 4.3 Section 5 is a long discussion without a formal result
Section~\ref{sec:ch3:coherence} ("Coherence as Barrier Versus Artifact") contains no theorem, lemma, or algorithm. At five paragraphs it is the longest section of the chapter aside from the introduction. Consider either (a) labeling it as a "Discussion" subsection or merging it with Section~\ref{sec:ch3:conclusion}, or (b) crystallizing the coherence dichotomy into a formal corollary or remark so it has a citable statement.

### 4.4 Claimed connection between Algorithm 2.1 and diagonal deletion is informal
The last paragraph of Section 5 (lines 712–722) claims that Algorithm 2.1 "is implicitly applying the same insight" as the diagonal deletion / Catalan-number bias argument. This is a potentially illuminating observation but is asserted without proof. A forward reference to a precise lemma (or a footnote with a brief argument) would strengthen the claim.

### 4.5 Line 503–504: "antisymmetry of $k$-step walks" is imprecise
The phrase "the antisymmetry of $k$-step walks forces the mean to zero" for odd $k$ is misleading. The correct argument is a parity/cancellation argument: for symmetric $\mathbf{W}$, each index walk and its reversal contribute equally in magnitude but—for odd $k$ under the zero-mean condition—cancel after summing. The word "antisymmetry" suggests the map $W_{ij} \to -W_{ij}$, which is a different argument. Use more precise language.

---

## 5. Minor / Polish

| Line(s) | Issue |
|---------|-------|
| 707 | `$\|\mH\|_{j\cdot}\|$` — LaTeX error; extra `\|` |
| 419 | "Lemma~A.1 in Appendix~\ref{app:ch3}" references a label that doesn't exist as a numbered lemma |
| 494 (vs. app. line 74) | Catalan number written in two inequivalent-looking forms; unify |
| 191–195 | Definition of $\mu_0$ uses entrywise $\ell_\infty$ norm; $\mu$ in Chapters 2 and 4 uses rowwise $\ell_{2,\infty}$. The conversion $\mu \leq \mu_0 \leq r\mu$ is stated once but not carried forward in Theorem~\ref{thm:ch3:rankr}, where $\mu_0$ appears in the rank-$r$ bound despite being an entrywise quantity |
| 739 | "$L = O(\sqrt{\log n})$" for Gaussian heteroscedastic noise: Gaussians are bounded almost surely only with a probability qualifier; technically $L$ should be bounded by $C\sqrt{\log n}$ *with high probability*, not deterministically |
| 860 | Transition to Chapter 4 describes the multi-observation setup as "$\bar{\mathbf{M}} = \mathbf{M}^\star + \bar{\mathbf{H}}$" — confirm this matches the model definition in `chapters/05-multiple-networks.tex` |
| App. lines 42–44 | The triangle inequality decomposition splits $\vx^\top\mathbf{H}^k\vy$ into $\sum_{i,j}(\vx^{(i)})^\top\mathbf{H}^k\vy^{(j)}$ — but the main text proof sketch (lines 401–411) only decomposes $\vx$, not both $\vx$ and $\vy$. The two accounts are inconsistent; the appendix version (decomposing both) requires an extra $O(\log^2 n)$ union bound factor that the main text doesn't mention |

---

## Summary Checklist

- [ ] Write full proofs for all six appendix sketches (App. B.1–B.6)
- [ ] Add App. B.7: full proof of Theorem~\ref{thm:ch3:symm} (symmetric noise concentration)
- [ ] Add App. B.8: full proof of Corollary~\ref{cor:ch3:eigenvalue} (eigenvalue perturbation), including the non-standard identity
- [ ] Add App. B.9: full proof of Theorem~\ref{thm:ch3:rankr} (rank-$r$ extensions)
- [ ] Convert "Mean Bound" appendix section into a properly labeled Lemma and fix the reference in Remark~\ref{rem:ch3:mean}
- [ ] Add numerical experiments illustrating the eigenvector bound (Theorem~\ref{thm:ch3:ev})
- [ ] Clarify "leading eigenvector" for asymmetric noise (left? right? singular vector?)
- [ ] Unify the dyadic-bucket description between main text and appendix for Lemma (unit vector decomp)
- [ ] Unify the Catalan number formula between main text (line 494) and appendix (app. line 74)
- [ ] Define $k_0$ explicitly in the rank-$r$ theorem statement
- [ ] Clarify the two-level coherence-free condition ($L \leq c_0\sigma\sqrt{n/\log^3 n}$ vs. $L = \widetilde{O}(\sigma)$)
- [ ] Fix LaTeX error `\|\mH\|_{j\cdot}\|` on line 707
- [ ] Flag symmetry-assumption violation in the Bernoulli network experiment (Section 6.3)
- [ ] Fix or explain matrix completion experiment parameters (signal strength condition may not hold for $\lambda^\star = 1$)
- [ ] Show the simplification of Corollary 3.1 to $n^{-1/2}$ rate for matrix completion
- [ ] Add one-line justification that $|\lambda| \geq |\lambda^\star|/2$ to close the Neumann convergence gap
- [ ] Verify $k_0$ formula when $L \approx \sigma$ and document the valid regime
- [ ] Verify "coherence-free eigenvalue" simplification holds for all $\mu_0 \in [1,n]$, not just small $\mu_0$
- [ ] Switch `\newcommand{\mA}` and `\newcommand{\mP}` to `\providecommand` to avoid cross-chapter conflicts
- [ ] Verify the multi-observation model in the Chapter 3 conclusion matches Chapter 4's actual setup
