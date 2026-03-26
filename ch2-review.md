# Chapter 2 Review: Items to Finish & Potential Issues

> **Source files:** `chapters/03-neurips-paper.tex`, `chapters/appendix-neurips.tex`  
> **Review date:** 2026-03-26

---

## 1. Incomplete / Missing Content

### 1.1 Appendix proofs are sketches, not full proofs
The appendix opens by explicitly calling itself "proof sketches and supporting arguments." For a thesis this is almost certainly insufficient — the full proofs from the NeurIPS paper need to be transplanted or written out in detail here. Affected sections:

- **App. A.1** (Lemma 2.1 tightness) — brief, 4-line sketch.
- **App. A.2** (Lemma 2.2 structural) — 3-line sketch.
- **App. A.3** (Theorem 2.1 rank-one upper bound) — 5-line sketch; the two-case split is stated but never carried out.
- **App. A.4** (Lemma 2.3 packing + Theorem 2.3 minimax) — sketch only; KL divergence computation completely elided.

### 1.2 Proof of Theorem 2.2 (rank-*r* upper bound) is missing entirely
The main text says *"the algorithm and proof appear in Appendix~\ref{app:ch2}"* (line 506), but the appendix contains no section proving Theorem 2.2. There is also no algorithm-correctness argument for the orthogonalization step.

### 1.3 Missing covering-argument appendix section
The remark after Lemma 2.3 (line 617–619) promises: *"A matching upper bound on $\log \mathcal{M}(\mathbb{K}_{r,\mu}, d_{2,\infty}, \delta)$ can be derived by a covering argument; see Appendix~\ref{app:ch2}."* No such section exists in the appendix.

### 1.4 Plug-in variance estimator claim is unproven
Lines 405–408 say the plug-in estimator $\hat{\sigma}^2 = \frac{2}{n(n+1)}\sum_{i\le j}(X_{ij} - \hat{M}_{ij})^2$ satisfies Assumption 2.3 *"as shown in Appendix~\ref{app:ch2}"* — but the appendix has no such derivation.

### 1.5 Missing figure for Rademacher noise
Section 6.1 (line 683) states three noise distributions are compared: **Gaussian, Laplace, and Rademacher**. The appendix has `fig:app:ch2:lap` (Laplace) and `fig:app:ch2:rankr3` (rank-3), but **no Rademacher figure exists anywhere** in the chapter or appendix. Either add the figure or remove the claim.

---

## 2. Notation / Consistency Issues

### 2.1 Inconsistent variable name in Algorithm 2.1, Step 4
Step 4 (lines 440–444) computes a sum over `\widetilde{X}_{jk}` (using `X`), then the inline note says *"where $\widetilde{M}_{jk}$ denotes entry $(j,k)$ of $\widetilde{\mathbf{M}}$"* (using `M`). The matrix is named `\mM` throughout the chapter; `X` appears nowhere else. This is a notation remnant from an earlier draft or a different paper — pick one name and use it consistently.

### 2.2 `\vone` defined in preamble — verify it compiles
Line 6 (`% \vone defined in thesis.tex preamble`) is a comment reminder. Confirm the preamble actually defines `\vone`; if not, it will silently fail.

---

## 3. Logical / Mathematical Gaps

### 3.1 Why uniform vectors violate Assumption 2.1 is asserted but not shown
Line 384–385 says *"Eigenvectors drawn uniformly from $\mathbb{S}^{n-1}$ violate it with high probability"* but neither that sentence nor Remark 2.1 provides any argument. Add a brief justification (a one-sentence concentration argument suffices).

### 3.2 Gap regime $\sigma\sqrt{n} < |\lambda^\star| < C_1\sigma\sqrt{n\log n}$ is unaddressed
- The coherence-free upper bound (Theorems 2.1 and 2.2) requires $|\lambda^\star| \ge C_1\sigma\sqrt{n\log n}$.
- The below-BBP minimax lower bound (Theorem 2.3) requires $|\lambda^\star| \le (6\sqrt{C_0})^{-1}\sigma\sqrt{n}$.
- The intermediate regime $\sigma\sqrt{n} \lesssim |\lambda^\star| \lesssim \sigma\sqrt{n\log n}$ is a dead zone: the spectral estimator is informative (above BBP) but the coherence-free bound does not apply. This gap is never acknowledged. Either close it or add a remark noting it is open.

### 3.3 Enormous constant $C_1 > 2400/\epsilon_0$ is unexplained
Assumption 2.2 (line 390) states $C_1 > 2400/\epsilon_0$ with no hint of where this comes from. In a thesis the constant should be traced back to the proof (which step requires it and what calculation produces 2400). If the proof is a sketch, at least add a pointer.

### 3.4 Remark after Lemma 2.3: classical lower bound "essentially tight" for small $\mu$
The remark (lines 614–619) asserts that when $\mu \lesssim \log n$ the classical bound is tight. This is stated without proof or reference. Add either a short argument or a citation.

---

## 4. Structural / Writing Issues

### 4.1 Proof sketch for Lemma 2.1 has an arithmetic step stated without justification
The appendix writes $1 - \sqrt{1-x} \ge x/2$ as a one-line inequality and uses it to convert $1-\alpha$ to $1/(2\theta^2)$. The step is correct but the intermediate algebra is skipped. For a thesis proof (even a sketch) the reader should be able to follow each equality — spell it out.

### 4.2 Algorithm 2.1 references `\hat{S}` but the normalization is subtle
Step 4 defines $\hat{S} = \sqrt{\sum_{j,k\in\hat{I}}\widetilde{X}_{jk}}$ as the normalization for $\hat{v}_j$. The square root of a sum of potentially negative entries can be imaginary. Either (a) note that this is well-defined on the high-probability event where the sum is positive, or (b) take the absolute value / handle the sign explicitly, to guard against a reader raising this concern.

### 4.3 Section 6.1 describes "a random rotation trick" with no citation or reference
Line 681 mentions *"a random rotation trick that controls $\mu = na^2$ while preserving the unit norm"* but neither cites a source nor elaborates. Add a citation or a brief description in the text or appendix.

### 4.4 Chapter-numbering reference in conclusion
Line 768: *"motivates Chapter~3"* — confirm this matches the actual thesis chapter numbering (the file is `04-aistats-paper.tex`, so Chapter 3 in the file is the AISTATS paper; make sure the cross-reference is correct).

---

## 5. Minor / Polish

| Line(s) | Issue |
|---------|-------|
| 6 | Comment `% \vone defined in thesis.tex preamble` — remove or verify |
| 157 | Section~\ref{sec:ch2:conclusion} — ensure label exists (it does, line 729) |
| 296 | In the proof sketch: `$\to \sqrt{\mu/n} \cdot \theta^{-2} = \sigma^2\sqrt{n\mu}/(2\sqrt{2}\|\lambda^\star\|^2)$` — the last equality needs $\theta^{-2} = \sigma^2 n / |\lambda^\star|^2$ made explicit |
| 406 | `$\hat{\sigma}^2 = \frac{2}{n(n+1)}\sum_{i\le j}(X_{ij} - \hat{M}_{ij})^2$` — `X` vs `M` inconsistency again |
| 590 | The $\delta$-range in Lemma 2.3 has two sides; confirm the range is non-empty (i.e., upper bound > lower bound), at least for $\mu \ge 12\log(12n)$ |
| 674 | "commodity hardware" — consider specifying if this is needed for reproducibility |

---

## Summary Checklist

- [ ] Write full proofs for App. A.1–A.4 (currently sketches)
- [ ] Add App. A.5: proof of Theorem 2.2 (rank-*r*)
- [ ] Add App. A.6: covering-number upper bound for $\mathbb{K}_{r,\mu}$
- [ ] Add App. A.7: plug-in variance estimator satisfies Assumption 2.3
- [ ] Add or remove the Rademacher noise figure
- [ ] Fix `\widetilde{X}` vs `\widetilde{M}` inconsistency in Algorithm 2.1
- [ ] Add justification for why uniform vectors violate Assumption 2.1
- [ ] Acknowledge (or close) the gap regime $\sigma\sqrt{n} \lesssim |\lambda^\star| \lesssim \sigma\sqrt{n\log n}$
- [ ] Trace constant $C_1 > 2400/\epsilon_0$ back to the proof
- [ ] Add argument or citation for "classical bound tight when $\mu \lesssim \log n$"
- [ ] Fix sign/imaginary issue with $\hat{S}$ in Algorithm 2.1
- [ ] Add citation/description for the "random rotation trick"
- [ ] Verify Chapter 3 cross-reference matches actual chapter numbering
- [ ] Confirm `\vone` is defined in `thesis.tex`
