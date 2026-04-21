# Presentation Script Draft  

---



## Title Slide — *Latent Space Embeddings: Fine-Grained Theory, Estimation, and Interpretation*

*Time estimate: ~30 seconds (cumulative: 0:30)*

**Script draft**

Hello everyone, and thank you all for being here. Today I'll present my dissertation, *Latent Space Embeddings*. We'll briefly cover the *Fine-Grained Theory* and *Estimation* parts, and then focus most of the talk on the *Interpretation* side. Let's get started.

%TODO: give a high level intro at title page

---



## Slide 1 — Motivation: Embedding Methods

*Time estimate: ~1 minute 30 seconds (cumulative: 2:00)*

**Script draft**

Embedding methods are everywhere in modern data analysis. At a high level, an embedding is a way of representing complex data, such as networks or natural language, as vectors, so that the important latent structure is captured geometrically.

These methods fall, very roughly, into two camps: linear embeddings and nonlinear embeddings. 
On the linear side, the unifying theme is a signal-plus-noise model, where computing the embedding reduces to %TODO: improve the phrase an eigenspace or singular subspace of an observed matrix. 
On the nonlinear side, we have many powerful and widely used methods, but because they are learned through complex optimization, usually highly nonconvex, they are much harder to analyze rigorously.

---



## Slide 2 — Thesis Roadmap

*Time estimate: ~1 minute (cumulative: 3:00)*

**Script draft**

The thesis consists of four projects. The first three develop the theory of linear embeddings, and I'll briefly summarize the main ideas and results from that side. The fourth project studies representation geometry in language models, and that will be the main focus of today's talk.
I will present a framework for understanding in-context learning through the geometry of hidden representations in transformers. 
I'll make this more clear as we go.

---



## Slide 3 — Part I: Linear Embedding — Theory and Results

*Time estimate: ~15 seconds (cumulative: 3:15)*

**Script draft**

So let's begin with Part I, linear embeddings.

**Transition**

---



## Slide 4 — The Linear Embedding Setup

*Time estimate: ~1 minute 30 seconds (cumulative: 4:45)*

**Script draft**

As I mentioned, the linear embedding setting starts from a signal-plus-noise model, where in particular the signal is low rank. 
This formulation covers many important examples.

In all of these, the goal is to recover \(U^\star\) using the leading eigenvectors of the observed matrix.

The error metric we focus on is the two-to-infinity norm, which controls the row-wise estimation error after an orthogonal alignment. 
two-to-infinity norm is important it provides theoretical foundation for many downstream tasks.

---



## Slide 5 — Coherence-aware Eigenvector Estimation

*Time estimate: ~2 minutes 30 seconds (cumulative: 7:15)*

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

*Time estimate: ~1 minute 30 seconds (cumulative: 8:45)*

**Script draft**

Once we have fine-grained row-wise control, we can tackle a richer setting. Here, we observe several weighted networks. They share a common low-rank signal, but each one has its own perturbation \(B_k\) that is node-sparse, meaning only a handful of rows and columns are nonzero.

And one of our goals here is to find which nodes are perturbed in each network.

Under this model, we can quantify the minimax lower bound for support recovery, and also establish that an SDP-based estimator attains this rate on a subclass of \(B\).

So again, the same theme: fine-grained spectral control directly translates into sharp detection guarantees.


---



## Slide 7 — What Linear Theory Gives Us — and What It Leaves Open

*Time estimate: ~2 minutes (cumulative: 10:45)*

**Script draft**

That wraps up Part I. 
The recurring message is that the linear structure is tractable enough to let us prove fine-grained, row-wise guarantees on how well the embedding recovers the latent target. 
On top of that, we can pin down minimax optimality and identify sharp phase transitions. And this kind of precision is what tells us when a problem is genuinely hard versus when our methods can still be improved.

That said, several questions remain open. 
In the sub-BBP, high-coherence regime, we have a lower bound but no matching estimator, and it would be very interesting to see whether a computationally efficient algorithm can close this gap.
Second, our bounds still depend somewhat loosely on things like the condition number and the eigengap, and I think a more refined analysis can tighten that up. 
And finally, extending these tools to noise matrices with dependent entries is a very natural and important direction.

---



## Slide 8 — Part II: Nonlinear Embeddings — The Geometry of In-Context Learning

*Time estimate: ~20 seconds (cumulative: 11:05)*

**Script draft**

Now let's move on to Part II, where we focus on one important example of nonlinear embeddings, namely the hidden representations inside transformers, and study them through the lens of in-context learning.

---



## Slide 9 — From Linear to Nonlinear

*Time estimate: ~1 minute 45 seconds (cumulative: 12:50)*

**Script draft**

Before diving into the specifics, let me make a few general remarks about the embeddings learned by modern deep neural networks.
There are many well-known examples, like word embeddings, variational autoencoders, or transformer hidden states more broadly, and by now they're everywhere in practice.

But there's a real disconnect between practice and theory here.
On the theory side, most of what we have only handles fairly idealized cases, and it can't really explain many of the new empirical phenomena we see in actual deep networks.

Our approach therefore sits in the middle ground between theory and practice.
We train a small transformer on synthetic data, where the data-generating process is fully specified by a probabilistic model.
Then we probe the resulting hidden geometry using standard statistical tools.
Because we have full control over the data-generating process, we can directly compare the learned representations to the underlying latent structure, and use that to understand the model's behavior.

And as we'll see, many of the concepts from linear embedding theory, turn out to be very useful for understanding this representation geometry. 
I'll make this concrete in the rest of the talk by studying in-context learning with a transformer.


---



## Slide 10 — Hidden Representations in Transformers

*Time estimate: ~1 minute 30 seconds (cumulative: 14:20)*

**Script draft**

At a high level, a transformer maps an input sequence \(s_1, \dots, s_t\) to a distribution over the next token \(s_{t+1}\), through a stack of layers. This diagram on the right gives a schematic view of that architecture.

The object we actually study is the hidden representation at some intermediate layer \(\ell\).
In our context, this hidden state is the embedding of interest, and the goal is to interpret what latent structure it carries.

Our strategy is like a gray-box approach: instead of dissecting the architecture in detail, we look at the geometry of these hidden states and ask how that geometry relates to the model's computation.

---



## Slide 11 — In-Context Learning

*Time estimate: ~2 minutes 45 seconds (cumulative: 17:05)*

**Script draft**

Now, the specific scenario we'll study through the lens of hidden representations is in-context learning.
In this setting, the model is given a prompt with a few-shot demonstrations, that is, input-output pairs from some underlying mapping, or task, \(f_k\), followed by a query token \(x_{T+1}\), and it has to predict the next token.
With enough demonstrations, the model typically does the right thing and outputs \(f_k(x_{T+1})\).
Importantly, this happens without any weight updates. 
The model is essentially learning the task purely from the prompt.

As a simple example, imagine \(f_k\) maps objects to their colors.
So we give the model Apple → Red, Lime → Green, and then prompt it with Plum, and we'd expect it to say Purple.

Now, ICL exhibits a lot of rich and seemingly disjoint phenomena, and one of our main goals is to build a unified framework that explains them. 
I'll introduce these phenomena gradually throughout the talk.

The mainstream explanation of ICL is that the model is performing implicit Bayesian inference. 
The idea is: the model has access to a family of tasks from pretraining; the demonstrations induce a posterior over which task is currently active; and once the task is inferred, the query is answered under that task.

A second key ingredient, implicitly built into this Bayesian factorization, is a Markov structure. 
That is, conditional on the latent task, the next token depends only on the current token, not on the full prompt history.
As we'll see, this Markov structure has strong geometric consequences for the hidden representations.

---



## Slide 12 — In-Context Learning: Three Synthetic Settings

*Time estimate: ~2 minutes 15 seconds (cumulative: 19:20)*

**Script draft**

Let's ground the discussion in a concrete setting: in-context linear regression, which we label \texttt{E2}. A task \(f_k\) is parameterized by a \(D\)-dimensional weight vector \(w_k\), and observations are generated as noisy linear responses \(y = x^\top w_k + \varepsilon\) with Gaussian noise. This gives us one worked example of ICL.

**Click — first-order Markov framing + E1 and E3 appear.**

In fact, linear regression is just one instance of a more general family. In each setting we consider, conditional on a latent task \(z\), the observed sequence is generated by a first-order Markov process, meaning the next token depends only on the current token, not on the whole history.

Beyond the \((x, f(x))\)-pair structure of E2, we study two additional settings. In \texttt{E1}, biased dice, the task is a probability vector \(p_k\) on the 6-face simplex, and each token is an i.i.d.\ multinomial roll given that vector. In \texttt{E3}, Markov chains, the task is a transition kernel \(P_k\) on \(S\) states, and each token is drawn from the current row of that kernel. For each setting, we train a small transformer from scratch on sequences generated this way.

**Click — Unified view appears.**

Across all three experiments, we adopt a single piece of terminology. In each setting, the sequence distribution \(\Pr(s_{1:T})\) is specified by a latent variable — the task — \(z \in \mathcal{Z}\), which fully determines the conditional law \(\Pr(s_{1:T} \mid z)\). Concretely, \(z\) is \(w_k\) for \texttt{E2}, \(p_k\) for \texttt{E1}, and \(P_k\) for \texttt{E3}. This latent-variable view will unify the theory and experiments throughout the rest of the talk.

---



## Slide 13 — In-Context Linear Regression: Pretraining and Loss

*Time estimate: ~1 minute 45 seconds (cumulative: 21:05)*

**Script draft**

Let me now describe how we actually pretrain the transformer, using linear regression as the concrete working example.

For the pretraining data, at the start of training we sample a fixed pool of \(K\) tasks, \(w_1, \ldots, w_K\), drawn i.i.d.\ from a Gaussian. For each training sequence, we sample one task \(w\) uniformly from this pool and generate input–output pairs \((x_t, y_t = x_t^\top w + \varepsilon_t)\) for \(t = 1, \ldots, T\).

**Click — population pretraining loss appears.**

Let me make precise what objective the transformer is being trained to minimize. We write the sequence as tokens \(s_1, s_2, \ldots\), where the odd-indexed tokens are inputs \(x_t\) and the even-indexed tokens are outputs \(y_t\). So \(\mathtt{TF}_\Psi(s_{1:2t-2}, x_t)\) is the transformer's prediction for \(y_t\), given the \(t-1\) prior demonstrations and the current query. The population pretraining loss \(L(\Psi)\) is the expected average per-position squared error across all \(T\) positions in the sequence, with the expectation taken jointly over the latent task, the inputs, and the noise.

**Click — training procedure appears.**

How do we actually minimize this loss? We train \(\Psi\) from scratch with online mini-batch optimization using AdamW. We initialize \(\Psi\) randomly, and at each step we draw a fresh batch of \(B\) sequences from the pretraining distribution and descend along the empirical mean squared error \(\hat L_B(\Psi)\) — symbolically, \(\Psi \leftarrow \mathrm{AdamW}(\Psi, \nabla_\Psi \hat L_B(\Psi))\). \(\hat L_B(\Psi)\) is just the per-position squared error averaged over the \(B\) sequences and \(T\) positions, and as the batch grows it converges to the population loss. Because every step draws fresh sequences, each sampled sequence is consumed in exactly one update.

**Click — replace training procedure with the Bayes-optimal remark.**

The reason we like this setup is that, under this data-generating process, the Bayes-optimal next-token predictor admits a closed-form expression for any prior on \(w\). That gives us a clean ground truth to compare the model's behavior against. And as we will see on the next slide, two natural priors on \(w\) yield two Bayes-optimal predictors, and therefore two distinct inference modes.

---



## Slide 14 — Two Modes from Two Priors on \(w\)

*Time estimate: ~2 minutes (cumulative: 23:05)*

**Script draft**

The pretraining setup we just described actually supports two conceptually different inference modes, depending on what prior we place over the task latent space. The slide opens with both modes already on screen so we can compare them directly.

We call the first one the Bayesian task retrieval mode, \texttt{M1}. Here the prior is the discrete uniform distribution over the \(K\) training tasks — the natural choice, because it achieves the optimal next-token prediction loss under the training distribution. Under this prior, the Bayes-optimal estimator for \(w\) takes the discrete MMSE form shown on the slide, and from it we obtain the Bayes-optimal next-token predictor. The cost is that the model has to memorize all \(K\) training tasks.

**Click — Mode M2 appears alongside.**

The second mode is extrapolative task learning, \texttt{M2}. Here the prior is the underlying continuous Gaussian that generated the training pool in the first place. The corresponding Bayes-optimal estimator turns out to be ridge regression, which operates over the entire latent space rather than retrieving a memorized task. Its loss under the training distribution is slightly worse than \texttt{M1}'s, but in exchange it does not require memorizing any training latents and can in principle generalize to latents that were never seen during training.

**Click — pretraining recap is replaced by the Key Questions box.**

Prior work has shown that, depending on the regime, the model can implement either of these two modes. The questions we want to answer are: how does the model actually implement them in its hidden representations, and how are the two modes related geometrically?

---



## Slide 15 — Mode M1 and Task Vectors

*Time estimate: ~1 minute 45 seconds (cumulative: 24:50)*

**Script draft**

So let's turn to the Bayesian task retrieval mode, M1. 
The closely related empirical concept here is the task vector, which gives us a natural geometric handle on this mode.
The basic observation, going back to Hendel and Todd's work, is that in-context learning compresses the demonstrations into a vector in the hidden representation space that summarizes the task.
They call this vector \(\theta_k\), the task vector.
In practice, for each task we estimate it as the empirical average of hidden states over sequences sharing that task.

The diagram on the slide walks through an extract-and-patch experiment that illustrates what the task vector actually does.
On the left, we run an ICL prompt and read off the task vector from the middle-layer hidden state at the final token position.
On the right, we then take a brand-new prompt with no demonstrations, just the single query token Corn, and inject the task vector into the middle-layer hidden state at the corresponding position.
The model now outputs Yellow on its own, as if it had seen the ICL prompt demonstrations.
So the task vector alone is enough to make the model perform the task.

**Transition**

So far the task vector is just an empirical object. To pin down what it really is, we go back to the Markov structure from earlier. 

---



## Slide 16 — A Statistical Framework for Hidden Representations

*Time estimate: ~2 minutes 15 seconds (cumulative: 27:05)*

**Script draft**

Recall that, by the Markov assumption, conditional on the latent task, the next-token distribution depends only on the task and the current token.
So if the hidden state is to support optimal next-token prediction, it too should be approximately a function of just these two variables.
That naturally suggests decomposing the hidden state as a two-way ANOVA over task and current token.

Here \(\mu_t\) is a position-dependent baseline that absorbs effects like positional encoding, \(\theta_k\) is the task effect, \(\nu_a\) is the token effect, \(\phi_{k,a}\) is the interaction between them, and \(\varepsilon_t\) is a residual term.
In this framework, the task vector from the previous slide is precisely the asymptotic task effect \(\theta_k\), whenever this limit is well-defined.

This decomposition gives us four idealized properties.
The first two, P0 and P1, come directly from the task vector picture.
P0 is stability: the residual \(\varepsilon_t\) vanishes as the context grows, so the task effect \(\theta_k\) has a well-defined limit.
P1 is additivity: the interaction term \(\phi_{k,a}\) is negligible, so the task and token contributions decouple.
This is exactly what makes the patching experiment work, because once additivity holds, swapping one task effect for another leaves the token contribution untouched.
The other two, P2 and P3, connect the framework to Bayesian inference.
P2 is interpolation: at finite context, the hidden state lies in the simplex spanned by the task vectors, up to a token term.
P3 is alignment: the simplex coefficients in that representation track the exact Bayesian posterior over tasks.

Taken together, these properties give us a clean picture: task vectors act as belief-state anchors, and the hidden state moves among them as the model updates its posterior over the latent task.
And under P0 through P3, we can explicitly construct a transformer whose hidden states satisfy these properties and that implements the Bayesian task-retrieval mode, so the four properties are not just descriptive but sufficient for M1.

We empirically validate all four properties in the paper, but in the interest of time, here we will focus on P3, alignment, since it is the property that most directly ties the geometry to Bayesian inference.

---




## Slide 17 — Empirical Validation: P3 (Alignment)

*Time estimate: ~1 minute 30 seconds (cumulative: 28:35)*

**Script draft**

To test alignment, we set up a two-step procedure that follows directly from the ANOVA decomposition.
First, we estimate each task vector on held-out data as a conditional mean.
Second, for each hidden state, we project the centered representation onto the simplex spanned by those task vectors, and obtain the coefficients \(\beta_{t,k}\).
We can then compare these coefficients directly to the exact Bayesian posterior \(\alpha_{t,k} = P(z=k \mid s_{\le t})\), which is available in closed form in our controlled setting.

The plot at the bottom shows the result.
For our M1 experiments, the training prior is a discrete distribution over three tasks, so the Bayesian posterior is a distribution over those same three candidate tasks. That gives three pairs of trajectories on the plot, one per task, and the sampled sequence here is drawn from the first task.
For each task k, the markers are the simplex coefficients \(\beta_{t,k}\) read off from the model, and the dashed curve of the same color is the corresponding exact Bayesian posterior \(\alpha_{t,k}\), both plotted against context length.
So if alignment holds, the markers of each color should land on the dashed curve of the same color.
And that is exactly what we see: as context grows, the model's coefficients track the Bayesian posteriors closely. The trajectory for the true task climbs toward one, the other two fall toward zero, and the markers stay on the dashed curves throughout.

So the coordinates in the hidden representation are not arbitrary. They genuinely encode the model's posterior belief over which task is being performed.

This is an interesting correlational result, but we want to further understand whether this geometry actually captures the model's computation in some causal sense.

---



## Slide 18 — Beyond Correlation: Causal Intervention

*Time estimate: ~2 minutes (cumulative: 30:35)*

**Script draft**

Since we have full control over both the model and the data-generating process, we can run direct intervention experiments.

The logic of the test is the following: if the model really carries out Bayesian inference through P2 and P3, then by picking a target posterior \(\alpha^\star\) and forcing the simplex coefficients to equal \(\alpha^\star\) inside the hidden representation, the model's next-token distribution should behave as if its actual posterior were \(\alpha^\star\).

Concretely, for each test sequence we sample a target posterior \(\alpha^\star\) uniformly from the simplex, remove the task-subspace component that the model naturally uses, and inject the component corresponding to \(\alpha^\star\) instead.
The steered model output should then be closer to the target next-token mixture than the unsteered baseline.

The figure at the bottom shows the result. 
For each target posterior \(\alpha^\star\) on the simplex, we plot the gap between the steered output and the target mixture, measured by KL divergence for E1 and E3, and by RMSE for E2.
Across all three settings, the steered output matches the target mixture much more closely than the unsteered baseline.

One thing worth pointing out is that the original task-vector patching from Hendel and Todd corresponds only to the vertices of the simplex, where \(\alpha^\star\) puts all of its mass on a single task. 
Our intervention is strictly more general, since we can steer to any point on the simplex. 
And the steering effect stays relatively uniform across it, which directly supports both the interpolation property P2 and the alignment property P3.


---



## Slide 19 — Mode M2: Extrapolative Task Learning

*Time estimate: ~1 minute 30 seconds (cumulative: 32:05)*

**Script draft**

When the training task pool is small, the model can simply memorize it and perform M1-style retrieval. But as the task diversity grows, memorizing every task becomes infeasible, and a second mode must emerge.
We call this mode M2, extrapolative task learning. Instead of retrieving a memorized task identity, the model uses the context itself to infer the underlying task on the fly.

Empirically, this is exactly what we see across the three experiments, and each case lines up with results from prior work.
In E1, the model behaves like an empirical unigram over the observed tokens.
In E2, it converges to ridge regression.
And in E3, it behaves like an empirical bigram.
Each of these is precisely the Bayes-optimal predictor when the prior is taken to be the true latent generative distribution.

The payoff is out-of-distribution generalization. 
Because the model infers the task from the context rather than retrieving it from a finite training pool, it can in principle predict for any task in the underlying latent space, including tasks that were never seen during training.


---



## Slide 20 — Phase Transition Between M1 and M2

*Time estimate: ~1 minute 45 seconds (cumulative: 33:50)*

**Script draft**

To map out when each mode actually shows up, we visualize the transition from M1 to M2 across the three experiments.
The three heatmaps each compare the model's prediction to the two idealized modes.
The x-axis is the training step on a log scale, and the y-axis is a measure of task diversity.
Blue means the model is closer to M1, red means it is closer to M2, and white means there is no clear preference.

We construct the heatmaps by comparing the model's output distribution to each of the two idealized mode distributions under KL divergence, and then taking the log ratio of the two KL values.

There are two clear trends.
First, if we fix the training step and raise task diversity, the model moves from blue to red.
Second, if we fix task diversity and keep training longer, the model also moves from blue to red.
Together, these two effects produce a clean diagonal boundary between the two modes, very much like a phase transition diagram.

This confirms the picture from the previous slide: the model really does operate in one of two distinct modes, and which one it picks depends on training step and task diversity in a structured way.

**Transition**

Precisely characterizing when M2 emerges is an interesting but very difficult question. 
So in the next few slides we focus on the geometric relation between M1 and M2 and ask whether the M2 regime might still be M1-style interpolation, just inside a small learned task subspace.

---




## Slide 21 — Majority/Minority Training Mixture

*Time estimate: ~1 minute 30 seconds (cumulative: 35:20)*

**Script draft**

To answer this question empirically, we design a data-generating process that supports both M1 and M2 inside the same model.
We construct two disjoint task pools and keep them fixed throughout training.
The majority pool contains just three tasks and receives a total sampling probability of \(0.9\).
The minority pool contains \(N_{\mathrm{minor}} = 2^m\) tasks and receives the remaining \(0.1\).

This setup gives us exactly the testbed we want.
On one hand, the majority tasks are frequent and few, so the model can form a clear majority-task subspace and perform M1-style retrieval over those three tasks.
On the other hand, as \(m\) grows, knowing each of the \(2^m\) minority tasks individually becomes infeasible, so the model is increasingly pushed toward extrapolative task learning on the minority side.
So both inference modes end up coexisting inside a single model, which lets us ask directly how they are related geometrically.

---

## Slide 22 — Simplex Trajectories Visualize M1 and M2

*Time estimate: ~2 minutes (cumulative: 37:20)*

**Script draft**

Based on this setup, we generate two visualizations side by side.
The left plot comes from E2, the linear regression experiment, and the right plot comes from Qwen2.5-7B, a real language model.
Let me walk through the construction using the left plot first.

We take the three majority task vectors and use them as the vertices of a simplex.
For example, the top vertex corresponds to the task vector of majority task 3.
We then sample sequences from each majority task, and at every position along the sequence, we project the model's hidden representation onto the subspace spanned by these three task vectors.
Connecting the projections across positions gives the blue curves, which trace the model's inference path from the first token all the way to the end of the context.

For the majority tasks, the trajectories start near the centroid of the simplex and move steadily toward the correct task vertex as more context accumulates, exactly the path we would expect from Bayesian inference under M1.
We also encode goodness-of-fit through the marker size: a larger marker means a larger \(R^2\), i.e., a larger fraction of the hidden state is explained by the task subspace.
By the end of the context, the majority trajectories sit on noticeably larger markers, with \(R^2\) climbing to around \(0.6\), meaning a substantial portion of the hidden state lies inside the task subspace.

We also sample sequences from OOD tasks, that is, tasks not in the training distribution, and project the hidden representation at selected positions onto the task subspace, showing in trajectories in red.   
The picture is very different. 
Their projections remain near the centroid and the \(R^2\) values stay small, which means the majority-task simplex explains very little of those hidden states. 
In other words, OOD computation or M2 mode is not happening mainly inside the same task-vector subspace. 
We see the same qualitative separation not only in the synthetic regression experiment but also in Qwen on selected language tasks.

**Transition**

So empirically, it suggests that the two modes operate in near orthogonal subspaces. 

---

## Slide 23 — Can M2 Stay in a Small Subspace?

*Time estimate: ~1 minute 45 seconds (cumulative: 39:05)*

**Script draft**

Now we want to back up the empirical near-orthogonality with a quantitative result.
The high-level message of the theorem on this slide is simple: if the task-subspace dimension \(k_\star\) is small relative to the latent degrees of freedom \(d_0\), then M2 representations cannot fit inside that subspace.

To make this precise, we look at the limiting hidden representation \(\mu_\star(z)\), defined as the long-context limit of the hidden state given a latent task \(z\) and a fixed token \(a_\star\).
Under mild regularity conditions on the decoder that maps the representation to the predicted distribution \(\hat p\), a packing argument gives a lower bound on the worst-case distance between \(\mu_\star(z)\) and any candidate subspace \(\mathcal{S}\) of dimension \(k_\star\).
The second term in the bound decays geometrically in the ratio \(d_0 / k_\star\), so as long as the latent degrees of freedom exceed the task-subspace dimension, M2 has to leave any small task subspace.

As a concrete example, in the latent Markov experiment we have \(d_0 = S - 1\), where \(S\) is the number of hidden states. So once the chain has even a moderate number of states, M2 cannot be implemented inside any small task subspace.

This is not yet as strong as a true orthogonality statement, but it gives a partial theoretical answer that mirrors what we just saw empirically.

---

## Slide 24 — Causal Double Dissociation

*Time estimate: ~1 minute 30 seconds (cumulative: 40:35)*

**Script draft**

Finally, we close the loop with a causal check on the role of each subspace.
We intervene on two subspaces at intermediate layers: the majority-task subspace tied to M1, and the near-orthogonal subspace identified for M2. Then we measure how the loss changes on majority, OOD, and minority tasks.

The table reports the relative loss degradation as a percentage, so a larger number means more damage to performance.
The pattern is a clean double dissociation.
Removing the majority-task subspace inflates the majority-task loss across the three experiments, while OOD and minority losses are barely touched.
Removing a few selected directions in the near-orthogonal subspace does the opposite: OOD and minority losses jump significantly, while majority-task performance moves only a few percent.

This is strong causal evidence that the two inference modes are implemented in distinct geometric components of the representation.

---

## Slide 25 — Part II Summary / Thank You

*Time estimate: ~1 minute (cumulative: 41:35)*

**Script draft**


Let me close by summarizing the main message of Part II and the broader takeaway of the thesis.

The main message of Part II is that hidden representation geometry gives a useful gray-box account of in-context learning. 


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

This slide tests whether the task-token interaction term is small. The interaction proportion is generally very low, especially in early to middle layers, so the additive decomposition into a task effect plus a token effect is a good approximation. That matters because it is what makes the task-vector interpretation clean.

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
