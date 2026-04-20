# Presentation Script Draft  

---

## Title Slide — *Latent Space Embeddings: Fine-Grained Theory, Estimation, and Interpretation*

*Time estimate: ~30 seconds*

**Script draft**

Hello everyone, and thank you all for being here. Today I'll present my dissertation, *Latent Space Embeddings*. We'll briefly cover the *Fine-Grained Theory* and *Estimation* parts, and then focus most of the talk on the *Interpretation* side. Let's get started.

---

## Slide 1 — Motivation: Embedding Methods

*Time estimate: ~1 minute 30 seconds*

**Script draft**

Embedding methods are everywhere in modern data analysis. At a high level, an embedding is a way of representing complex data—such as networks or natural language—as vectors, so that the important latent structure is captured geometrically.

These methods fall, very roughly, into two camps: linear embeddings and nonlinear embeddings. 
On the linear side, the unifying theme is a signal-plus-noise model, where computing the embedding reduces to recovering an eigenspace or singular subspace of an observed matrix. 
On the nonlinear side, we have many powerful and widely used methods, but because they are learned through complex optimization, usually highly nonconvex, they are much harder to analyze rigorously.

---

## Slide 2 — Thesis Roadmap

*Time estimate: ~1 minute*

**Script draft**

The thesis consists of four projects. The first three develop the theory of linear embeddings, and I'll briefly summarize the main ideas and results from that side. The fourth project studies representation geometry in language models, and that will be the main focus of today's talk.
I will present a framework for understanding in-context learning through the geometry of hidden representations in transformers. 
I'll make this more clear as we go.

---

## Slide 3 — Part I: Linear Embedding — Theory and Results

*Time estimate: ~15 seconds*

**Script draft**

So let's begin with Part I, linear embeddings.

**Transition**

---

## Slide 4 — The Linear Embedding Setup

*Time estimate: ~1 minute 30 seconds*

**Script draft**

As I mentioned, the linear embedding setting starts from a signal-plus-noise model, where in particular the signal is low rank. 
This formulation covers many important examples.

In all of these, the goal is to recover \(U^\star\) using the leading eigenvectors of the observed matrix.

The error metric we focus on is the two-to-infinity norm, which controls the row-wise estimation error after an orthogonal alignment. 
two-to-infinity norm is important it provides theoretical foundation for many downstream tasks.

---

## Slide 5 — Coherence-aware Eigenvector Estimation

*Time estimate: ~2 minutes 30 seconds*

**Script draft**

Once we care about row-wise error, coherence plays a central role.
Essentially it measures the largest row norm of \(U^\star\). 
The naive spectral estimator has an intrinsic dependence on 
the coherence, and a natural question is whether we can do better than this.

We start with the homoscedastic setting. 
Above the BBP transition threshold, with some technical conditions, we can  get rid of the dependence on mu after some correction.
So above the threshold, the \(\sqrt{\mu}\) penalty is not intrinsic. 
Only below the BBP threshold, there would be an avoidable dependence in the minimax sense.

Controlling the coherence parameter is a recurring theme throughout the first part of my thesis. 
The next step is to extend this picture to heteroscedastic noise. 
Here the noise matrix has independent entries and is no longer symmetric. 
It turns out that the key technical difficulty is controlling this bilinear form. 
We prove a sharper matrix moment bound that cleanly separates the role of coherence. 
So basically, when the first term dominates, there is again no dependence on \(\mu\). 
This yields sharper two-to-infinity eigenspace bounds with explicit, near-optimal dependence on parameters like \((\sigma, L, \mu)\).

---

## Slide 6 — Multiple Weighted Networks

*Time estimate: ~1 minute 30 seconds*

**Script draft**

Once we have fine-grained row-wise control, we can tackle a richer setting. Here, we observe several weighted networks. They share a common low-rank signal, but each one has its own perturbation \(B_k\) that is node-sparse — meaning only a handful of rows and columns are nonzero.

And one of our goals here is to find which nodes are perturbed in each network.

Under this model, we can quantify the minimax lower bound for support recovery, and also establish that an SDP-based estimator attains this rate on a subclass of \(B\).

So again, the same theme — fine-grained spectral control directly translates into sharp detection guarantees.


---

## Slide 7 — What Linear Theory Gives Us — and What It Leaves Open

**Script draft**

That concludes Part I. The recurring message is that the linear structure is tractable enough to let us prove fine-grained, row-wise guarantees on how well the embedding recovers the latent target. On top of that, we can pin down minimax optimality and identify sharp phase transitions like BBP and SNR thresholds — and this kind of precision is what tells us when a problem is genuinely hard versus when our methods can still be improved.

At the same time, there are important open problems. In the sub-BBP and high-coherence regime, the lower bound is known but no estimator matches it; this may point to a genuine computational barrier. The resolvent analysis could likely be sharpened further by going beyond the current truncation arguments. And extending these results to noise matrices with substantial dependence remains largely open.

**Transition**

With that in mind, I’ll now move to Part II, where the setting becomes nonlinear and learned—but the same geometric language still turns out to be useful.

---

## Slide 8 — Part II: Nonlinear Embeddings — The Geometry of In-Context Learning

**Script draft**

The second half of the talk shifts from estimating a mathematically explicit embedding to interpreting a learned one. The setting is transformers and in-context learning, where the relevant embedding is the hidden representation inside the network.

What I want to argue is that even though the model is nonlinear and trained end-to-end, concepts from Part I—subspaces, projections, orthogonality, and phase transitions—still provide an organizing framework.

**Transition**

Let me first explain the gap between what theory usually handles and what modern models actually do in practice.

---

## Slide 9 — From Linear to Nonlinear

**Script draft**

There is a real disconnect between practice and theory here. In practice, learned deep representations are the standard object. But much of the theory we have either assumes a nearly fixed feature map, as in random feature or NTK-style analyses, or focuses on relatively shallow models. In real deep learning, the feature map is itself learned and adaptive, which makes the usual tools much less effective.

Our approach is therefore deliberately gray-box. We train a small transformer on synthetic data where the data-generating process is fully controlled. Then we probe the resulting hidden geometry using statistical tools such as ANOVA, regression, and causal intervention. Because we control the latent task and the sequence structure, we can formulate testable hypotheses and verify them directly.

So rather than trying to write down a full closed-form theory of deep learning, we use controlled experiments to isolate the geometry that appears to matter.

**Transition**

To make that concrete, I’ll first say what object inside the transformer we are calling the embedding.

---

## Slide 10 — Hidden Representations in Transformers

**Script draft**

A transformer maps an input sequence \(s_1, \dots, s_t\) to a distribution over the next token \(s_{t+1}\) through a stack of layers. The object we study is the hidden activation \(h_t^{(\ell)}\) at some intermediate layer \(\ell\). In this talk, that hidden state is the embedding of interest.

The goal is not just to predict well, but to interpret what structure this hidden state carries. So the strategy is a gray-box one: we look at the geometry of hidden states and ask how that geometry relates to the model’s computation and predictions.

**Transition**

The particular phenomenon we study is in-context learning.

---

## Slide 11 — In-Context Learning

**Script draft**

In-context learning means the model sees several demonstration pairs and then predicts the answer for a new query—without changing its weights. Abstractly, there is some task \(f_k\), the model reads examples like \(x_1, f_k(x_1), \dots, x_T, f_k(x_T)\), and then it is asked to predict \(f_k(x_{T+1})\).

A useful way to think about this is Bayesian inference over tasks. The model has some family of tasks available from pretraining, and the demonstrations induce a posterior over which task is currently active. Once the task is inferred, the query is answered under that task. The second ingredient is a Markov structure: conditional on the latent task, the next token depends only on the current token, not the whole past. That structural assumption ends up having strong geometric implications for the hidden representations.

So the framework rests on two pillars: Bayesian inference over latent tasks, and Markov structure over sequences.

**Transition**

To make all of this precise, let me move to a concrete controlled experiment.

---

## Slide 12 — In-Context Linear Regression

**Script draft**

The central synthetic experiment is in-context linear regression. Here a task is parameterized by a vector \(w \in \mathbb{R}^D\), and each observation is generated by
\[
y = x^\top w + \varepsilon.
\]
At the start of training we sample a fixed pool of tasks \(w_1, \dots, w_K\). During training, each sequence first samples one task from that pool, then generates input-output pairs from that linear model. The transformer is trained from scratch on these sequences.

This setup is helpful because the Bayes-optimal next-token predictor can be characterized explicitly. So we can compare what the transformer learns to well-defined idealized inference rules, instead of reasoning only qualitatively.

**Transition**

That comparison naturally leads to two distinct modes of in-context inference.

---

## Slide 13 — Two Modes from Two Priors on \(w\)

**Script draft**

The same pretraining setup supports two conceptually different inference modes, depending on what prior we place on the task parameter \(w\).

In **Mode M1**, the prior is the empirical training pool: a discrete distribution over the finitely many training tasks. The Bayes-optimal predictor is then a discrete MMSE estimator, which effectively retrieves among memorized training tasks. In **Mode M2**, the prior is the underlying continuous Gaussian distribution that generated the tasks. In that case the Bayes-optimal estimator is ridge regression, which extrapolates in the latent task space rather than retrieving a memorized item.

So M1 is Bayesian task retrieval from a finite menu, whereas M2 is extrapolative task learning over a continuous latent space. Prior work had identified these two modes behaviorally. Our question is: how do they appear in the hidden representation, and how are they related geometrically?

**Transition**

To answer that, we study not just one setting, but three synthetic experiments with a shared structural property.

---

## Slide 14 — Three Synthetic Experiments

**Script draft**

We use three controlled experiments. In E1, the latent task is a biased die, so the observation sequence is iid categorical. In E2, the latent task is the regression vector \(w\), giving continuous Gaussian observations. In E3, the latent task is a Markov transition kernel, so the sequence itself has nontrivial temporal dependence.

These experiments differ in modality and structure, but they share one key property: conditional on the latent task \(z\), the process is first-order Markov. That means context can in principle be compressed into a belief about \(z\), and that common structure is what allows us to look for a shared geometric mechanism across all three cases.

**Transition**

The first mode, M1, is closely tied to an object called a task vector.

---

## Slide 15 — Mode M1 and Task Vectors

**Script draft**

A task vector is a direction in hidden-state space that encodes which task the model is performing. Operationally, it is estimated by averaging hidden states over many sequences with the same latent task and then centering. Prior work showed that these directions can often be extracted and, when patched into a new context, can steer the model toward a corresponding task.

The key intuition from this slide is that demonstrations induce a middle-layer hidden direction identifying the task, and that direction is not merely descriptive. When it is injected into an appropriate context, the model can behave as though it has switched tasks. That makes task vectors a plausible geometric substrate for M1-style Bayesian task retrieval.

**Transition**

To move beyond that intuition, we next put task vectors inside a more formal statistical decomposition.

---

## Slide 16 — A Statistical Framework for Hidden Representations

**Script draft**

The Markov assumption suggests decomposing the hidden state by latent task and current token using a two-way ANOVA-style model:
\[
h_t \approx \mu_t + \theta_k + \nu_a + \phi_{k,a} + \varepsilon_t.
\]
Here \(\mu_t\) is a position-dependent mean, \(\theta_k\) is the task effect, \(\nu_a\) is the token effect, \(\phi_{k,a}\) is an interaction term, and \(\varepsilon_t\) is residual noise. In this framework, the task vector is the asymptotic task effect.

This leads to four idealized properties. P0 is stability: hidden states become almost determined by task and current token. P1 is additivity: the interaction term is small. P2 is interpolation: the hidden state can be expressed as a convex combination of task vectors plus a token term. And P3 is alignment: the simplex coefficients in that convex combination track the Bayesian posterior over tasks.

The interpretation is that task vectors act as belief-state anchors. The hidden state moves among them as the model updates its posterior over the latent task.

**Transition**

A particularly important property is P3, because it connects geometry directly to Bayesian inference.

---

## Slide 17 — Empirical Validation: P3 (Alignment)

**Script draft**

To test alignment, we first estimate each task vector on held-out data as a conditional mean. Then, for each hidden state, we project the centered representation onto the simplex spanned by those task vectors and obtain coefficients \(\beta_{t,k}\). Those coefficients can be compared directly to the exact Bayesian posterior \(\alpha_{t,k} = P(z=k \mid s_{\le t})\), which is analytically known in our controlled setting.

What the plots show is that, as context grows, the fitted simplex coefficients from the model closely track the Bayesian posterior curves. So the coordinates in hidden space are not arbitrary—they behave like a representation of posterior belief over tasks.

That is a strong correlation result. But the next question is whether this geometry is actually causal for the model’s computation.

**Transition**

To answer that, we intervene directly on the task-vector subspace.

---

## Slide 18 — Beyond Correlation: Causal Intervention

**Script draft**

Here the idea is to test whether the task-vector decomposition is mechanistic rather than merely descriptive. We choose a target posterior \(\alpha^\star\), remove the model’s naturally occurring task-subspace component, and replace it with the component corresponding to \(\alpha^\star\). In other words, we overwrite the model’s internal belief state in the task-vector basis.

If P2 and P3 really govern computation, then after this intervention the model’s next-token distribution should behave as though its posterior were \(\alpha^\star\). And that is exactly what we observe: across the three experiments, steering the task component substantially improves agreement with the target posterior mixture compared with leaving the hidden state untouched.

So this slide provides causal evidence that the task-vector subspace is not just correlated with M1 inference—it actually supports it.

**Transition**

That covers the retrieval mode. Let me now turn to the second mode, which is the one responsible for extrapolation and OOD generalization.

---

## Slide 19 — Mode M2: Extrapolative Task Learning

**Script draft**

For small task diversity, it is feasible for the model to memorize the training task pool and perform M1-style retrieval. But as the number of tasks grows, that strategy becomes increasingly implausible, and a second mode emerges. In that mode, the model uses context statistics to learn or infer the underlying task on the fly rather than retrieving a memorized task identity.

Behaviorally, we see this across the experiments. In E1, the model begins to behave like an empirical unigram estimator. In E2, it approaches ridge regression. In E3, it behaves like an empirical bigram model. The key conceptual point is that M2 can generalize to out-of-distribution tasks, because it is operating in the underlying latent space rather than only among the finitely many training tasks.

**Transition**

The next slide shows that the shift from M1 to M2 is not gradual in an unstructured way; it appears as a phase transition.

---

## Slide 20 — Phase Transition Between M1 and M2

**Script draft**

These heatmaps compare the model’s prediction to the two idealized modes. Blue means the model is closer to M1 retrieval, red means it is closer to M2 extrapolation, and white is the phase boundary.

There are two clear trends. First, if I fix the amount of training and increase task diversity, the model moves from blue to red. Second, if I fix task diversity and continue training, the model also moves from blue to red. And importantly, the transition happens earlier when diversity is higher, which produces the diagonal phase boundary.

So the takeaway is that M1 and M2 are not just two descriptive labels. They are algorithmic phases, and task diversity plays the role of a control parameter.

**Transition**

To understand how these two phases coexist geometrically, we designed a more targeted majority–minority training mixture.

---

## Slide 21 — Majority/Minority Training Mixture

**Script draft**

In this setup, the training data is generated from two disjoint task pools. The majority pool contains just three tasks and receives ninety percent of the training mass. The minority pool contains \(2^m\) tasks but shares only ten percent of the probability mass.

This construction is useful because the majority tasks are frequent enough for the model to form a clear majority-task subspace and perform M1 retrieval there. At the same time, as the minority pool grows, the model becomes increasingly pressured to use an extrapolative strategy for rare and OOD tasks. So this setup lets us study both inference modes in one model and ask how their underlying subspaces are related.

**Transition**

The first geometric picture comes from projecting trajectories into the majority-task simplex.

---

## Slide 22 — Simplex Trajectories Visualize M1 and M2

**Script draft**

Here we take the three majority task vectors, use them as vertices of a simplex, and project average hidden states into their span. For majority tasks, the trajectories begin near the centroid—corresponding roughly to a uniform prior—and move steadily toward the correct task vertex as more context arrives. The explained variance \(R^2\) also approaches one. That is exactly what we would expect from Bayesian task retrieval.

For OOD tasks, the picture is completely different. Their projections remain near the centroid and the \(R^2\) values stay small, which means the majority-task simplex explains very little of those hidden states. In other words, OOD computation is not happening mainly inside the same task-vector basis. We see the same qualitative separation not only in the synthetic regression experiment but also in Qwen on selected language tasks.

**Transition**

That raises the next natural question: could M2 still live in some small learned subspace, just not this particular one?

---

## Slide 23 — Can M2 Stay in a Small Subspace?

**Script draft**

This slide gives an informal negative answer. Suppose I try to force the M2 representations into some subspace \(S\) of dimension \(k^\star\). The theorem says that if the latent task variation has effective rank \(d_0\), and \(k^\star\) is too small relative to \(d_0\), then the representation must stay a nontrivial distance away from \(S\). So unless the underlying latent variation is already genuinely low-dimensional, M2 cannot be confined to a small task subspace.

The interpretation is straightforward. M1 can be implemented by interpolating among memorized task vectors, because it only needs a finite set of anchors. M2 is different: it has to represent variation across the latent space itself. In the latent Markov setting, for example, that means variation across the full state simplex, not just along a few stored directions.

**Transition**

The final main result tests this geometric separation causally.

---

## Slide 24 — Causal Double Dissociation

**Script draft**

Here we intervene on two different subspaces: the majority-task subspace associated with M1, and a near-orthogonal subspace associated with M2. Then we measure how much each intervention hurts performance on majority, OOD, and minority tasks.

The pattern is a clean double dissociation. Removing the majority-task subspace selectively hurts majority-task inference, while leaving OOD and minority performance comparatively intact. Removing the orthogonal subspace does the opposite: it selectively hurts OOD and minority performance while leaving majority-task inference much less affected.

This is strong causal evidence that the two inference modes are implemented in distinct geometric components of the representation, rather than one simply being a noisier version of the other.

**Transition**

Let me close by summarizing the main message of Part II and the broader takeaway of the thesis.

---

## Slide 25 — Part II Summary / Thank You

**Script draft**

The main message of Part II is that hidden representation geometry gives a useful gray-box account of in-context learning. First, task vectors provide a principled way to represent latent tasks, and their geometry explains Bayesian task retrieval, or M1. Second, extrapolative task learning, or M2, is supported by a near-orthogonal subspace that becomes important as task diversity increases. Third, the transition between these modes behaves like a phase transition, and the geometry of hidden states makes that transition visible.

Stepping back to the thesis as a whole, the connecting thread is that ideas from linear embedding theory—subspaces, projections, orthogonality, and phase transitions—continue to organize how we think about nonlinear learned representations. The mathematics is very different, but the geometric viewpoint remains surprisingly powerful.

Thank you very much. I’m happy to take questions.

---

# Backup / Q&A Notes

These are shorter talk tracks for appendix slides that seem most useful during questions.

---

## Backup Slide — Future Directions

**Script draft**

There are three directions I’m especially interested in. First, extending the framework beyond Markov tasks: when long-range dependence matters, the compact task-vector picture may fail, and it would be useful to understand what replaces it. Second, making the M1-to-M2 transition more formal, especially characterizing thresholds in more general settings. Third, developing a more principled perturbation theory for nonlinear embeddings, so that the geometric analysis is less linearized and more native to deep learned representations.

---

## Backup Slide — Empirical Validation: P0 (Stability)

**Script draft**

This slide tests P0, the claim that hidden states become increasingly determined by the latent task and current token. The residual variance ratio decreases toward zero across positions, layers, and all three experiments. So at longer context, the unexplained within-cell variation becomes very small, which supports the idea that the representation is stabilizing around a task-and-token-conditioned mean.

---

## Backup Slide — Empirical Validation: P1 (Additivity)

**Script draft**

This slide tests whether the task-token interaction term is small. The interaction proportion is generally very low—especially in early to middle layers—so the additive decomposition into a task effect plus a token effect is a good approximation. That matters because it is what makes the task-vector interpretation clean.

---

## Backup Slide — Empirical Validation: P2 (Interpolation)

**Script draft**

Here we test whether hidden states are well described as convex combinations of task vectors plus a token term. The \(R^2\) values are close to one across positions and layers in all three experiments, which means the simplex interpolation model captures most of the variation. So P2 holds quite strongly in these controlled settings.

---

## Backup Slide — From Task Vectors to Bayesian Prediction

**Script draft**

This slide gives the constructive intuition behind the framework. If P0 through P3 hold, then upper transformer layers can implement Bayesian task retrieval by storing task-conditional transition kernels in the weights, using the task-vector component as a key to retrieve them, and then mixing them according to the posterior coefficients. The connection to MLPs as key-value memories is the intuition here.

---

## Backup Slide — Higher Task Diversity Leads to Better OOD Prediction

**Script draft**

This is one of the clearest behavioral signatures of M2. As task diversity increases, OOD performance improves substantially across all three experiments, while in-distribution performance changes much less. That is exactly what we would expect if the model is moving away from memorized retrieval and toward a latent-space extrapolation strategy.

---

## Backup Slide — Development of Near-Orthogonal Subspaces

**Script draft**

This slide tracks the projection of OOD hidden states onto the learned majority-task subspace over training. Early in training, OOD states still align substantially with that subspace. But when task diversity is high, the projection \(R^2\) drops during training toward zero. So the model is not keeping OOD computation inside the same geometry; it is moving that computation into a nearly orthogonal subspace.

---

## Backup Slide — Causal Double Dissociation: Setup

**Script draft**

This is the intervention setup behind the double-dissociation result. We ablate a chosen subspace by subtracting the projection of the hidden state onto that subspace at an intermediate layer, and then we measure relative loss degradation on majority, OOD, and minority tasks. The normalization by zero-shot loss makes the effect sizes more interpretable across task types.

---

## Backup Slide — Causal Double Dissociation: What the Orthogonal Subspace Stores

**Script draft**

This slide asks what information is actually stored in the orthogonal subspace. The probe results suggest it is not mainly Bayesian task identity. Instead, it stores prediction-relevant context statistics: unigram statistics in E1, ridge-style predictive information in E2, and bigram statistics in E3. So the orthogonal subspace seems to support the statistics needed for extrapolative inference.

---

## Backup Slide — Finite-Context Stability Is Worse Under M2

**Script draft**

This result helps explain why M2 is harder to confine geometrically. Under regularity conditions, the conditional variance of hidden states can decay exponentially fast under M1, but only on the order of \(1/t\) under M2. So at realistic context lengths, M2 remains more diffuse. That either creates larger variation inside the task subspace or pushes the representation out of that subspace, which is consistent with the near-orthogonality phenomenon.

---

## Backup Slide — When the Framework Fails: Non-Markovian Tasks

**Script draft**

Everything in the main framework depends on the conditional Markov property. This backup example deliberately breaks that assumption using a planted Dyck-language task with long-range bracket dependencies. In that setting, the model can either memorize large parts of the prefix or try to compress more global state variables, so the task-vector picture is no longer guaranteed.

---

## Backup Slide — Non-Markovian Tasks

**Script draft**

This slide shows what failure looks like empirically. The residual variance spikes exactly at positions where long-range bracket matching matters, so P0 fails: hidden states are not well determined by the latent task and the current token alone. On the right, a simple two-dimensional probe clusters hidden states by the full Dyck prefix, which suggests prefix memorization rather than compact task-vector geometry. So the framework is not an architectural law of transformers; it depends on the training distribution having the right Markov structure.

---

## Backup Slides — References

**Script draft**

I would usually not speak to the references slide unless asked. I keep it here mainly to acknowledge the prior literature on task vectors, in-context learning, and the spectral-estimation papers that the first half of the talk is based on.
