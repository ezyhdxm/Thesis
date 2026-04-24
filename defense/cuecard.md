# Defense Cue Card

> Compact talking cues per click. **Bold** = must‑say phrases. `▸` = click trigger.
> Times are *slide / cumulative*.

---

## Title — *Latent Space Embeddings*  · ~1m / **1:00**

- Welcome; thanks for coming.
- Two parts: **(I)** Fine‑grained theory & estimation of linear embeddings · **(II)** Interpretation of nonlinear (transformer) embeddings.
- Part I ≈ 10 min high‑level; Part II is the main focus.

---

## 1 — Motivation: Embedding Methods · ~1:30 / **2:30**

- **Embeddings** = represent complex data (networks, text, …) **as vectors** so latent structure is geometric.

▸ **Linear vs. nonlinear comparison**
- Linear: unifying **signal‑plus‑noise** model → embedding = **eigen / singular subspace**.
- Nonlinear: powerful but **learned via nonconvex optimization**, hard to analyze rigorously.

---

## 2 — Thesis Roadmap · ~1:00 / **3:30**

- Four projects total. First three = linear embedding theory (briefly summarized).

▸ **Part II item appears**
- Fourth project = **representation geometry in language models** → main focus today.
- Framework for **understanding ICL via hidden‑state geometry**.

---

## 3 — Part I title slide · ~0:15 / **3:45**

- "Let's begin with Part I, linear embeddings."

---

## 4 — Linear Embedding Setup · ~1:30 / **5:15**

- **Signal‑plus‑noise** model with **low‑rank signal**; covers many examples.
- Goal: recover \(U^\star\) via leading eigenvectors of observed matrix.
- Error metric = **two‑to‑infinity norm** → controls **row‑wise error** after orthogonal alignment; foundation for downstream tasks.

---

## 5 — Coherence‑aware Eigenvector Estimation · ~2:30 / **7:45**

- Row‑wise error ⇒ **coherence \(\mu\)** matters (largest row norm of \(U^\star\)).
- Naive spectral estimator has **intrinsic \(\sqrt{\mu}\) penalty**. Can we do better?

▸ **Above‑BBP debiased estimator** (homoscedastic)
- Above BBP, with mild conditions, **the \(\sqrt{\mu}\) penalty is removable** after correction.

▸ **Below‑BBP minimax lower bound**
- Below BBP, the \(\mu\)‑dependence is **unavoidable** in minimax sense.

▸ **Heteroscedastic alert block**
- Coherence control is the **recurring theme** of Part I.
- Extension to heteroscedastic noise; key tool = **sharper bilinear‑form moment bound**.
- When the leading term dominates ⇒ **no \(\mu\)‑dependence** again.
- Yields sharp \(\ell_{2,\infty}\) bounds with **near‑optimal \((\sigma, L, \mu)\)** dependence.

---

## 6 — Multiple Weighted Networks · ~1:30 / **9:15**

- Several weighted networks, **shared low‑rank signal** + **node‑sparse perturbations \(B_k\)**.
- Goal: identify **which nodes are perturbed** in each network.

▸ **Support recovery / SDP block**
- **Minimax lower bound** for support recovery.
- **SDP estimator attains the rate** on a subclass of \(B\).
- Same theme: **fine‑grained spectral control ⇒ sharp detection**.

---

## 7 — What Linear Theory Gives & Leaves Open · ~2:00 / **11:15**

- Recurring message: linear structure is **tractable enough for fine‑grained, row‑wise guarantees**.
- Pin down **minimax optimality** + **sharp phase transitions** ⇒ tells us when problems are genuinely hard.

▸ **Open questions**
- **Sub‑BBP, high‑coherence**: lower bound but no matching efficient estimator.
- Tighten dependence on **condition number / eigengap**.
- Extend to **dependent‑entry** noise matrices.

---

## 8 — Part II title slide · ~0:20 / **11:35**

- "Now Part II — hidden representations of transformers, viewed through ICL."

---

## 9 — From Linear to Nonlinear · ~1:45 / **13:20**

- Many learned embeddings (word2vec, VAEs, transformer states) — ubiquitous in practice.
- **Disconnect** between practice and theory; existing theory handles only idealized cases.
- Our **middle‑ground** approach: small transformer + **fully specified synthetic data** + statistical probes.
- Full control of data ⇒ can compare learned representation to **ground‑truth latent structure**.

▸ **Bridge banner ("Despite the gap…")**
- Concepts from **linear embedding theory transfer** to analyzing this geometry.

---

## 10 — Hidden Representations in Transformers · ~1:30 / **14:50**

- Transformer maps \(s_1,\dots,s_t \mapsto\) distribution over \(s_{t+1}\) via stacked layers.

▸ **Inner layers + arrows**
- Stack of layers successively transforming the input.

▸ **Highlight layer \(\ell\), "What is the embedding?"**
- Object of study = **hidden representation at intermediate layer \(\ell\)**.
- Goal: **interpret what latent structure it carries**.

▸ **Gray‑box approach**
- Don't dissect architecture; study **geometry of hidden states** ↔ model's computation.

---

## 11 — In‑Context Learning · ~2:45 / **17:35**

- Setup: prompt = demos from task \(f_k\) + query → model predicts next token.
- With enough demos, model returns \(f_k(x_{T+1})\).

▸ **Apple / Lime / Plum example**
- Task = object → color. Apple→Red, Lime→Green, then Plum→?

▸ **"Purple" answer**
- Expected output.

▸ **"ICL exhibits many phenomena…"**
- ICL has many **rich, seemingly disjoint phenomena** → goal: a **unifying framework**.

▸ **Bayesian‑inference column**
- Mainstream view: ICL = **implicit Bayesian inference** over a family of pretraining tasks; demos form a posterior; answer conditional on inferred task.

▸ **Markov‑structure column**
- Quietly built in: **Markov property** — given task, next token depends only on current.
- Has **strong geometric consequences** for hidden states (preview).

---

## 12 — Three Synthetic Settings · ~2:15 / **19:50**

- **E2 = in‑context linear regression**: task = weight \(w_k\); \(y = x^\top w_k + \varepsilon\).

▸ **First‑order Markov framing + E1, E3 appear**
- All three settings: conditioned on latent task, sequence is **first‑order Markov**.
- **E1 = biased dice** (task = simplex \(p_k\), i.i.d. multinomial).
- **E3 = Markov chains** (task = transition kernel \(P_k\)).
- Train **small transformer from scratch** per setting.

▸ **Unified latent‑variable view**
- Each setting: latent task **\(z \in \mathcal{Z}\)** fully determines \(\Pr(s_{1:T} \mid z)\).
- \(z = w_k\) (E2), \(p_k\) (E1), \(P_k\) (E3). Unifies theory + experiments.

---

## 13 — ICL Linear Regression: Pretraining & Loss · ~1:45 / **21:35**

- Pretraining data: fixed pool of \(K\) tasks \(w_1,\dots,w_K\) i.i.d. Gaussian; per sequence, sample one \(w\) uniformly + generate \((x_t, y_t)\).

▸ **Population pretraining loss**
- Tokens: odd = \(x_t\), even = \(y_t\). \(\mathtt{TF}_\Psi\) predicts each \(y_t\) from prior demos + query.
- Loss = **expected per‑position squared error**, averaged over \(T\) positions, expectation joint over task / inputs / noise.

▸ **Training procedure**
- From scratch with **online mini‑batch AdamW**; fresh batches each step ⇒ each sequence used once.

▸ **Bayes‑optimal remark**
- Under this DGP, **Bayes‑optimal predictor has closed form** for any prior on \(w\) ⇒ clean ground truth.
- Two natural priors ⇒ two distinct **inference modes** (next slide).

---

## 14 — Two Modes from Two Priors · ~2:00 / **23:35**

- **M1 — Bayesian task retrieval**: prior = uniform on \(K\) training tasks (loss‑optimal under training distribution).
- Bayes‑optimal estimator = **discrete MMSE**; cost = must memorize all \(K\) tasks.

▸ **M2 appears**
- **M2 — extrapolative task learning**: prior = **continuous Gaussian** that generated the pool.
- Bayes‑optimal estimator = **ridge regression**; loss slightly worse, but **no memorization** + can generalize to unseen latents.

▸ **Key Questions box**
- Prior work: model can implement either mode.
- Our questions: **how is each mode implemented in hidden representations**, and **how are M1 and M2 related geometrically**?

---

## 15 — Mode M1 and Task Vectors · ~1:45 / **25:20**

- **Task vector** = empirical handle on M1 (Hendel & Todd).
- ICL **compresses demos into a single vector** \(\theta_k\) in hidden space summarizing the task.
- Estimated as **average hidden state** over sequences with that task.
- Diagram = **extract‑and‑patch experiment**:
  - Left: read \(\theta_k\) from middle‑layer hidden state at final token of an ICL prompt.
  - Right: inject \(\theta_k\) into a **demo‑free** prompt with just "Corn" → model outputs **"Yellow"**.
- ⇒ **Task vector alone is enough** to make the model perform the task.
- *Transition*: empirical so far; to pin down what it really is, return to Markov structure.

---

## 16 — Statistical Framework for Hidden Representations · ~2:15 / **27:35**

- Markov ⇒ next token depends only on **task + current token**.
- ⇒ Hidden state should also be approximately a function of these two.
- Decomposition: **two‑way ANOVA over task & token**.
- Terms: \(\mu_t\) baseline, **\(\theta_k\) task effect**, \(\nu_a\) token effect, **\(\phi_{k,a}\) interaction**, \(\varepsilon_t\) residual.
- Task vector = **asymptotic task effect \(\theta_k\)** (when limit exists).

▸ **P0, P1**
- **P0 stability**: residual vanishes as context grows ⇒ \(\theta_k\) well‑defined.
- **P1 additivity**: interaction \(\phi_{k,a}\) negligible ⇒ task and token decouple.
- This is **why patching works** — swapping task effects leaves token contribution intact.

▸ **P2, P3**
- **P2 interpolation**: at finite context, hidden state lies in **simplex of task vectors** (+ token term).
- **P3 alignment**: simplex coefficients **track the exact Bayesian posterior** over tasks.

▸ **Viewpoint / Existence box**
- Picture: task vectors = **belief‑state anchors**; hidden state moves among them as posterior updates.
- Under P0–P3, can **explicitly construct a transformer** implementing M1 ⇒ properties are **sufficient**, not just descriptive.
- Today: focus on **P3 (alignment)** — most direct tie to Bayesian inference.

---

## 17 — Empirical Validation: P3 (Alignment) · ~1:30 / **29:05**

- Two‑step procedure straight from the ANOVA decomposition.

▸ **Step 1: estimate task vectors**
- Estimated on **held‑out data** as conditional means.

▸ **Step 2: project onto simplex**
- Project each centered hidden state onto simplex of task vectors → coefficients **\(\beta_{t,k}\)**.

▸ **"Compare against Bayesian posterior" caption**
- Compare \(\beta_{t,k}\) directly to **closed‑form posterior** \(\alpha_{t,k}=P(z=k\mid s_{\le t})\).

▸ **Trajectory plot + takeaway**
- Three panels = E1 / E2 / E3; 3 candidate tasks per panel (color‑coded).
- **Dashed = posterior**, **markers = simplex coefficients**.
- Sequences from task 1 ⇒ blue posterior climbs to 1 with more context.
- **Markers track dashed curves closely** ⇒ strong evidence for **P3**: hidden geometry encodes the Bayesian posterior **through the task vectors**.
- Note: this is **correlational** — next slide shows causal evidence.

---

## 18 — Beyond Correlation: Causal Intervention · ~2:00 / **31:05**

- Question: do simplex coefficients **drive** computation, or are they passive readout?
- Recipe (orange box): P2 says hidden state = task‑subspace component + residual; P3 says coefficients ≈ posterior.
- ⇒ Forcing coefficients from natural \(\beta_t\) to any **\(\alpha^\star\)** should make the next‑token output behave as if posterior were \(\alpha^\star\).

▸ **Intervention + Prediction box**
- Pick arbitrary \(\alpha^\star\) on simplex.
- **Subtract** current task‑subspace component, **add** \(\alpha^\star\) component; leave rest untouched.
- Predicted output = mixture of per‑task next‑token distributions weighted by \(\alpha^\star\).

▸ **Simplex‑difference figure (E1/E2/E3)**
- Per experiment: two triangles side by side; each point = a different \(\alpha^\star\); color = gap to target (KL for E1/E3, RMSE for E2). Lighter = closer.
- Left triangle = original output vs target; right = **steered**.
- **Steered triangles uniformly light** ⇒ steering produces target distribution across all settings.
- Original task‑vector patching = **only simplex corners**; we generalize to **any convex combination** ⇒ **causal evidence for P2 + P3**.

---

## 19 — Mode M2: Extrapolative Task Learning · ~1:15 / **32:20**

- M2 = **context‑based task inference**, prior = **true generative distribution on \(z\)** (not memorized pool).

▸ **Functional form**
- Pins down M2 in each setting: E1 = **empirical unigram**; E2 = **ridge regression**; E3 = **empirical bigram**.

▸ **Payoff**
- Infers task from context ⇒ predicts for **any task in latent space** ⇒ **OOD generalization** (M1 cannot reach this).

▸ **From M1 to M2 alert**
- Control knob = **task diversity \(K\)**.
- Small \(K\) ⇒ model memorizes ⇒ **M1**; large \(K\) ⇒ memorization infeasible ⇒ **M2**.
- Empirically verified across all three experiments (heatmaps in backup).
- *Transition*: is M2 actually just M1 in a small **learned** subspace? Next few slides answer geometrically.

---

## 20 — Majority/Minority Training Mixture · ~1:30 / **33:50**

- Design DGP where **both M1 and M2 coexist in one model**: two disjoint, fixed task pools.

▸ **Majority pool**
- **3 tasks**, total prob **0.9**.

▸ **Minority pool**
- \(N_{\mathrm{minor}} = 2^m\) tasks, total prob **0.1**.

▸ **Motivation alert: bullet 1**
- Majority tasks are **frequent + few** ⇒ model forms a clean **majority‑task subspace** (M1‑style).

▸ **Bullet 2**
- As \(m\) grows, minority tasks become unmemorizable ⇒ pushed toward **M2**.

▸ **Bottom alert**
- Both modes coexist in **one** model ⇒ can study **how they relate geometrically**.

---

## 21 — Simplex Trajectories Visualize M1 and M2 · ~2:00 / **35:50**

- Two plots side by side: **left = E2 (linear regression)**, **right = Qwen2.5‑7B**.

▸ **Vertices**
- **Three majority task vectors = simplex vertices** (e.g., top vertex = majority task 3).

▸ **Project**
- Sample sequences per majority task; **project hidden states** at selected positions onto subspace spanned by the three task vectors.

▸ **Trace (marker‑size convention)**
- Connect projections across positions → **trajectory**; **marker size = projection \(R^2\)**.

▸ **Majority tasks (M1) — bullet 1**
- **Blue trajectories** start near centroid → walk toward correct task vertex as context grows.

▸ **Bullet 2 — \(R^2\) climb**
- End trajectories sit on **larger markers, \(R^2 \approx 0.6\)** ⇒ substantial portion lives in task subspace.

▸ **Bullet 3 — Bayesian connection**
- Path matches **M1 Bayesian collapse**: simplex coefficients track posterior collapsing onto true task.

▸ **OOD tasks (M2) — bullet 1**
- **Red trajectories** = OOD sequences projected onto same subspace; **all small \(R^2\)**.

▸ **Bullet 2 — orthogonality**
- ⇒ M2 computation lives **largely orthogonal** to majority‑task subspace.

▸ **Bullet 3 — Qwen confirmation**
- Same qualitative separation in **Qwen2.5‑7B** on selected language tasks.
- *Transition*: empirically the two modes operate in **near‑orthogonal subspaces**.

---

## 22 — Can M2 Stay in a Small Subspace? · ~1:45 / **37:35**

- Want a **quantitative** version of the empirical near‑orthogonality.
- Idea: if **task‑subspace dim \(k_\star\) is small** vs. **latent dof \(d_0\)**, M2 representations **cannot fit** inside it.
- Look at limiting representation \(\mu_\star(z)\) (long‑context limit given \(z\), fixed \(a_\star\)); mild regularity on decoder.

▸ **Boxed distance lower bound**
- **Packing argument** ⇒ lower bound on worst‑case distance from \(\mu_\star(z)\) to any subspace \(\mathcal{S}\) of dim \(k_\star\).
- Second term **decays geometrically in \(d_0/k_\star\)**.

▸ **Interpretation alert**
- As long as \(d_0 > k_\star\), **M2 must leave any small task subspace**.

▸ **Concrete: latent Markov**
- E3: \(d_0 = S - 1\). Even moderate \(S\) ⇒ M2 can't live in any small task subspace.

▸ **Bottom line**
- Not full orthogonality, but **partial theoretical answer mirroring the empirics**.

---

## 23 — Synthesis: One Framework, Many ICL Phenomena · ~1:15 / **38:50**

- *Top row*: three established ICL phenomena — **task vectors** (Hendel & Todd), **in‑context Bayesian inference**, **OOD generalization with task diversity** (Raventós).
- *Middle box (our framework)*: (1) Markov structure → **ANOVA decomposition**; (2) **P0–P3** characterize geometric form; (3) splits into **two near‑orthogonal subspaces** for M1 and M2.
- *Upward arrows*: framework **explains all three phenomena above**.
  - **P0 + P1 ⇒ task vectors** (column directions of decomposition).
  - **P3 ⇒ in‑context Bayesian inference** (simplex weights *are* the posterior).
  - **Near‑orthogonal M2 subspace ⇒ OOD generalization**.
- *Bottom row — what this thesis adds* (2 verified ✓, 1 open):
  - **Bottom‑left (✓)**: causal steering to **any** simplex point (not just corners as in H&T) — verified across all three settings.
  - **Bottom‑middle (✓)**: same M1/M2 geometry **transfers to a real LLM (Qwen2.5‑7B)**.
  - **Bottom‑right (open)**: clean **theoretical characterization of the M1↔M2 phase transition** is future work — flagged as the most natural next question.

---

## 24 — Summary / Thank You · ~1:15 / **40:05**

- Unifying theme: **geometry of representations** — analyzed *exactly* in the linear regime, *statistically* when learned.
- *Part I*: **sharp spectral theory** — \(\ell_{2\to\infty}\) recovery, **coherence‑aware estimators**, matching minimax bounds at phase transitions.
- *Part II*: **statistical framework for hidden geometry** — ICL as **two near‑orthogonal modes** (retrieval + extrapolation); **causal predictions verified** on synthetic data and a real LLM.

▸ **Connecting thread (teal alert)**
- Part I tools (**subspaces, projections, orthogonality, phase transitions**) are exactly what we use in Part II.
- *"Different mathematical setting, same geometric intuition."*

▸ **Thank you card**
- "Thank you. Happy to take questions."

---

# Backup / Q&A Cues

---

## Future Directions
- (1) Beyond Markov tasks (long‑range dependence; what replaces task vector?).
- (2) **Formalize M1↔M2 transition**, characterize thresholds.
- (3) Principled **perturbation theory for nonlinear embeddings**.

---

## P0 (Stability) backup
- Residual variance ratio **decreases toward 0** across positions, layers, all three experiments ⇒ representation stabilizing around task‑and‑token mean.

## P1 (Additivity) backup
- Interaction proportion **very low**, especially early/middle layers ⇒ additive task + token approximation is good ⇒ task‑vector picture is clean.

## P2 (Interpolation) backup
- \(R^2\) **close to 1** across positions/layers in all three experiments ⇒ simplex interpolation captures most variation.

## Task Vectors → Bayesian Prediction backup
- Under P0–P3, upper layers can implement Bayesian retrieval: store task‑conditional kernels in weights, use task‑vector component as **key**, mix by posterior coefficients (MLPs as **key‑value memories**).

---

## Phase Transition M1↔M2 backup
- Sweep **(training step, task diversity)** plane; compare model to each idealized mode under KL.
- Blue = closer to M1, red = closer to M2, white = boundary.

▸ **Setup block**
- Each cell = **log‑ratio of two KLs**; sign = which mode wins.

▸ **Interpretation block**
- (1) Higher diversity ⇒ blue → red. (2) More training ⇒ blue → red. Result: clean **diagonal phase boundary**.

▸ **Bottom alert**
- Precise threshold = **open**; motivates the question: is M2 just M1 in a small learned subspace?

---

## Higher Diversity → Better OOD backup
- OOD performance improves with diversity; **in‑distribution barely changes** ⇒ signature of moving from memorization to **latent‑space extrapolation**.

## Development of Near‑Orthogonal Subspaces backup
- Track OOD projection onto majority subspace **over training**.
- Early: substantial alignment. With high diversity: \(R^2\) **drops toward 0** ⇒ OOD computation moves into a **near‑orthogonal subspace**.

---

## Causal Double Dissociation backup
- Intervene on **majority subspace (M1)** and on **near‑orthogonal subspace (M2)** at intermediate layers; measure relative loss change on majority / OOD / minority.

▸ **Loss‑degradation table**
- Larger % = more damage.
- Remove majority subspace ⇒ **majority loss inflates**, OOD/minority barely touched.
- Remove near‑orthogonal directions ⇒ **OOD/minority losses jump**, majority almost unchanged.

▸ **Double‑dissociation alert**
- ⇒ Strong **causal evidence** that the two modes live in **distinct geometric components**.

## Double Dissociation: Setup backup
- Ablation = subtract projection onto chosen subspace at intermediate layer.
- Normalize by **zero‑shot loss** for cross‑task comparability.

## Double Dissociation: What the Orthogonal Subspace Stores backup
- Probes: **not** mainly Bayesian task identity.
- Stores **prediction‑relevant statistics**: unigram (E1), ridge‑style info (E2), bigram (E3).
- ⇒ Orthogonal subspace supports the statistics needed for **extrapolative inference**.

---

## Finite‑Context Stability backup
- Conditional variance: **exponential decay under M1**, only **\(1/t\) under M2**.
- ⇒ At realistic context lengths M2 is **more diffuse** ⇒ either inflates variation in task subspace or pushes representation out of it ⇒ consistent with near‑orthogonality.

---

## Non‑Markovian Tasks backup
- Framework relies on conditional Markov property. Planted **Dyck language** breaks it (long‑range bracket matching).
- Empirically: residual variance **spikes** at long‑range positions ⇒ **P0 fails**; 2D probe **clusters by full Dyck prefix** ⇒ prefix memorization rather than compact task vectors.
- ⇒ Framework is **not architectural law** — depends on training distribution having Markov structure.

---

## References backup
- Skip unless asked. Acknowledges prior work on task vectors, ICL, and spectral estimation.
