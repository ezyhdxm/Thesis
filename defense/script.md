# Presentation Script Draft  

---



## Title Slide — *Latent Space Embeddings: Fine-Grained Theory, Estimation, and Interpretation*

*Time estimate: ~1 minute (cumulative: 1:00)*

**Script draft**

Hello everyone, and thank you for being here. Today I'll present my dissertation, *Latent Space Embeddings*, which has two parts.

The first part covers the *Fine-Grained Theory and Estimation* side. It develops sharper statistical guarantees for a family of classical embedding methods — the kind that recover low-rank structure from an observed matrix. I'll spend about 10 minutes giving the high-level picture and pointing to a few open directions.

The rest of the talk focuses on the *Interpretation* side. There, we study the hidden representations of transformers under the setting of in-context learning, combining controlled experiments with a small amount of theory.

Let's get started.

%TODO: give a high level intro at title page

---



## Slide 1 — Motivation: Embedding Methods

*Time estimate: ~1 minute 30 seconds (cumulative: 2:30)*

**Script draft**

Embedding methods are everywhere in modern data analysis. At a high level, an embedding is a way of representing complex data, such as networks or natural language, as vectors, so that the important latent structure is captured geometrically.

[click → linear vs.\ nonlinear comparison]

These methods fall, very roughly, into two camps: linear embeddings and nonlinear embeddings. 
On the linear side, the unifying theme is a signal-plus-noise model, where computing the embedding reduces to %TODO: improve the phrase an eigenspace or singular subspace of an observed matrix. 
On the nonlinear side, we have many powerful and widely used methods, but because they are learned through complex optimization, usually highly nonconvex, they are much harder to analyze rigorously.

---



## Slide 2 — Thesis Roadmap

*Time estimate: ~1 minute (cumulative: 3:30)*

**Script draft**

The thesis consists of four projects. The first three develop the theory of linear embeddings, and I'll briefly summarize the main ideas and results from that side.

[click → Part II item appears]

The fourth project studies representation geometry in language models, and that will be the main focus of today's talk.
I will present a framework for understanding in-context learning through the geometry of hidden representations in transformers. 
I'll make this more clear as we go.

---



## Slide 3 — Part I: Linear Embedding — Theory and Results

*Time estimate: ~15 seconds (cumulative: 3:45)*

**Script draft**

So let's begin with Part I, linear embeddings.

**Transition**

---



## Slide 4 — The Linear Embedding Setup

*Time estimate: ~1 minute 30 seconds (cumulative: 5:15)*

**Script draft**

As I mentioned, the linear embedding setting starts from a signal-plus-noise model, where in particular the signal is low rank. 
This formulation covers many important examples.

In all of these, the goal is to recover \(U^\star\) using the leading eigenvectors of the observed matrix.

The error metric we focus on is the two-to-infinity norm, which controls the row-wise estimation error after an orthogonal alignment. 
two-to-infinity norm is important it provides theoretical foundation for many downstream tasks.

---



## Slide 5 — Coherence-aware Eigenvector Estimation

*Time estimate: ~2 minutes 30 seconds (cumulative: 7:45)*

**Script draft**

Once we care about row-wise error, coherence plays a central role.
Essentially it measures the largest row norm of \(U^\star\). 
The naive spectral estimator has an intrinsic dependence on 
the coherence, and a natural question is whether we can do better than this.

[click → Above-BBP debiased estimator]

We start with the homoscedastic setting. 
Above the BBP transition threshold, with some technical conditions, we can get rid of the dependence on mu after some correction.
So above the threshold, the \(\sqrt{\mu}\) penalty is not intrinsic. 

[click → Below-BBP minimax lower bound]

Only below the BBP threshold, there would be an avoidable dependence in the minimax sense.

[click → Heteroscedastic-noise alert block]

Controlling the coherence parameter is a recurring theme throughout the first part of my thesis. 
The next step is to extend this picture to heteroscedastic noise. 
Here the noise matrix has independent entries and is no longer symmetric. 
It turns out that the key technical difficulty is controlling this bilinear form. 
We prove a sharper matrix moment bound that cleanly separates the role of coherence. 
So basically, when the first term dominates, there is again no dependence on \(\mu\). 
This yields sharper two-to-infinity eigenspace bounds with explicit, near-optimal dependence on parameters like \((\sigma, L, \mu)\).

---



## Slide 6 — Multiple Weighted Networks

*Time estimate: ~1 minute 30 seconds (cumulative: 9:15)*

**Script draft**

Once we have fine-grained row-wise control, we can tackle a richer setting. Here, we observe several weighted networks. They share a common low-rank signal, but each one has its own perturbation \(B_k\) that is node-sparse, meaning only a handful of rows and columns are nonzero.

And one of our goals here is to find which nodes are perturbed in each network.

[click → support-recovery / SDP block]

Under this model, we can quantify the minimax lower bound for support recovery, and also establish that an SDP-based estimator attains this rate on a subclass of \(B\).

So again, the same theme: fine-grained spectral control directly translates into sharp detection guarantees.


---



## Slide 7 — What Linear Theory Gives Us — and What It Leaves Open

*Time estimate: ~2 minutes (cumulative: 11:15)*

**Script draft**

That wraps up Part I. 
The recurring message is that the linear structure is tractable enough to let us prove fine-grained, row-wise guarantees on how well the embedding recovers the latent target. 
On top of that, we can pin down minimax optimality and identify sharp phase transitions. And this kind of precision is what tells us when a problem is genuinely hard versus when our methods can still be improved.

[click → Open questions]

That said, several questions remain open. 
In the sub-BBP, high-coherence regime, we have a lower bound but no matching estimator, and it would be very interesting to see whether a computationally efficient algorithm can close this gap.
Second, our bounds still depend somewhat loosely on things like the condition number and the eigengap, and I think a more refined analysis can tighten that up. 
And finally, extending these tools to noise matrices with dependent entries is a very natural and important direction.

---



## Slide 8 — Part II: Nonlinear Embeddings — The Geometry of In-Context Learning

*Time estimate: ~20 seconds (cumulative: 11:35)*

**Script draft**

Now let's move on to Part II, where we focus on one important example of nonlinear embeddings, namely the hidden representations inside transformers, and study them through the lens of in-context learning.

---



## Slide 9 — From Linear to Nonlinear

*Time estimate: ~1 minute 45 seconds (cumulative: 13:20)*

**Script draft**

Before diving into the specifics, let me make a few general remarks about the embeddings learned by modern deep neural networks.
There are many well-known examples, like word embeddings, variational autoencoders, or transformer hidden states more broadly, and by now they're everywhere in practice.

But there's a real disconnect between practice and theory here.
On the theory side, most of what we have only handles fairly idealized cases, and it can't really explain many of the new empirical phenomena we see in actual deep networks.

Our approach therefore sits in the middle ground between theory and practice.
We train a small transformer on synthetic data, where the data-generating process is fully specified by a probabilistic model.
Then we probe the resulting hidden geometry using standard statistical tools.
Because we have full control over the data-generating process, we can directly compare the learned representations to the underlying latent structure, and use that to understand the model's behavior.

[click → bridge banner ("Despite the gap…")]

And as we'll see, many of the concepts from linear embedding theory, turn out to be very useful for understanding this representation geometry. 
I'll make this concrete in the rest of the talk by studying in-context learning with a transformer.


---



## Slide 10 — Hidden Representations in Transformers

*Time estimate: ~1 minute 30 seconds (cumulative: 14:50)*

**Script draft**

At a high level, a transformer maps an input sequence \(s_1, \dots, s_t\) to a distribution over the next token \(s_{t+1}\), through a stack of layers. This diagram on the right gives a schematic view of that architecture.

[click → inner layers + arrows fill in]

So inside this dashed box, you can think of the transformer as a stack of layers that successively transform the input.

[click → highlight layer $\ell$, hidden-state arrow + "What is the embedding?" alert]

The object we actually study is the hidden representation at some intermediate layer \(\ell\).
In our context, this hidden state is the embedding of interest, and the goal is to interpret what latent structure it carries.

[click → "Gray-box approach" line]

Our strategy is like a gray-box approach: instead of dissecting the architecture in detail, we look at the geometry of these hidden states and ask how that geometry relates to the model's computation.

---



## Slide 11 — In-Context Learning

*Time estimate: ~2 minutes 45 seconds (cumulative: 17:35)*

**Script draft**

So the specific scenario we'll study, through the lens of hidden representations, is in-context learning, or ICL.

The setup is as follows. 
We give the model a prompt with a few demonstrations, that is, input-output pairs from some underlying task \(f_k\). 
Then we append a query token, and ask the model to predict the next token.
And what we observe is that, with enough demonstrations, the model would output \(f_k(x_{T+1})\), just as expected.

[click → Apple/Lime/Plum example]

Here's a simple example. Say the task maps objects to their colors. 
We show the model Apple to Red, Lime to Green, and then we ask about Plum.

[click → "Purple" answer]

And we'd expect it to say Purple.

[click → "ICL exhibits many phenomena …" remark]

Now, ICL exhibits many rich phenomena that seem disjoint. 
One of our main goals is to build a framework that ties them together.
I'll introduce these pieces gradually throughout the talk.

[click → Bayesian-inference column]

The mainstream explanation of ICL is that the model is doing implicit Bayesian inference. 
The idea goes like this: the model has seen a family of tasks during pretraining; the demonstrations let it form a posterior over which task is active; and once it has inferred the task, it answers the query based on that task.

[click → Markov-structure column]

There's a second ingredient that's quietly built into this Bayesian factorization, and that's a Markov structure. 
Once we condition on the latent task, the next token depends only on the current one, not on the full history of the prompt.
And as we'll see, this Markov structure has strong geometric consequences for the hidden representations.

---



## Slide 12 — In-Context Learning: Three Synthetic Settings

*Time estimate: ~2 minutes 15 seconds (cumulative: 19:50)*

**Script draft**

Let's consider a concrete setting: in-context linear regression, which we label \texttt{E2}. 
A task \(f_k\) is parameterized by a \(D\)-dimensional weight vector \(w_k\), and observations are generated as noisy linear responses \(y = x^\top w_k + \varepsilon\) with Gaussian noise. 

[click → first-order Markov framing + E1 and E3 appear]

This is just one instance of a more general family. In each setting we consider, conditioned on a latent task \(z\), the observed sequence is generated by a first-order Markov process, meaning the next token depends only on the current token, not on the whole history.

Beyond the \((x, f(x))\)-pair structure of E2, we study two additional settings. In \texttt{E1}, biased dice, the task is a probability vector \(p_k\) on the 6-face simplex, and each token is an i.i.d.\ multinomial roll given that vector. In \texttt{E3}, Markov chains, the task is a transition kernel \(P_k\) on \(S\) states, and each token is drawn from the current row of that kernel. For each setting, we train a small transformer from scratch on sequences generated this way.

[click → unified latent-variable view]

Across all three experiments, we adopt a single piece of terminology. In each setting, the sequence distribution \(\Pr(s_{1:T})\) is specified by a latent variable — the task — \(z \in \mathcal{Z}\), which fully determines the conditional law \(\Pr(s_{1:T} \mid z)\). Concretely, \(z\) is \(w_k\) for \texttt{E2}, \(p_k\) for \texttt{E1}, and \(P_k\) for \texttt{E3}. This latent-variable view will unify the theory and experiments throughout the rest of the talk.

---



## Slide 13 — In-Context Linear Regression: Pretraining and Loss

*Time estimate: ~1 minute 45 seconds (cumulative: 21:35)*

**Script draft**

Let me now describe how we actually pretrain the transformer, using linear regression as the concrete working example.

For the pretraining data, at the start of training we sample a fixed pool of \(K\) tasks, \(w_1, \ldots, w_K\), drawn i.i.d.\ from a Gaussian. For each training sequence, we sample one task \(w\) uniformly from this pool and generate input–output pairs \((x_t, y_t = x_t^\top w + \varepsilon_t)\) for \(t = 1, \ldots, T\).

[click → population pretraining loss]

Let me make precise what objective the transformer is being trained to minimize. We write the sequence as tokens \(s_1, s_2, \ldots\), where the odd-indexed tokens are inputs \(x_t\) and the even-indexed tokens are outputs \(y_t\). So \(\mathtt{TF}_\Psi(s_{1:2t-2}, x_t)\) is the transformer's prediction for \(y_t\), given the \(t-1\) prior demonstrations and the current query. The population pretraining loss \(L(\Psi)\) is the expected average per-position squared error across all \(T\) positions in the sequence, with the expectation taken jointly over the latent task, the inputs, and the noise.

[click → training procedure]

How do we actually minimize this loss? We train \(\Psi\) from scratch with online mini-batch optimization using AdamW. We initialize \(\Psi\) randomly, and at each step we draw a fresh batch of \(B\) sequences from the pretraining distribution and descend along the empirical mean squared error \(\hat L_B(\Psi)\) — symbolically, \(\Psi \leftarrow \mathrm{AdamW}(\Psi, \nabla_\Psi \hat L_B(\Psi))\). \(\hat L_B(\Psi)\) is just the per-position squared error averaged over the \(B\) sequences and \(T\) positions, and as the batch grows it converges to the population loss. Because every step draws fresh sequences, each sampled sequence is consumed in exactly one update.

[click → Bayes-optimal remark replaces the training procedure]

The reason we like this setup is that, under this data-generating process, the Bayes-optimal next-token predictor admits a closed-form expression for any prior on \(w\). That gives us a clean ground truth to compare the model's behavior against. And as we will see on the next slide, two natural priors on \(w\) yield two Bayes-optimal predictors, and therefore two distinct inference modes.

---



## Slide 14 — Two Modes from Two Priors on \(w\)

*Time estimate: ~2 minutes (cumulative: 23:35)*

**Script draft**

The pretraining setup we just described actually supports two conceptually different inference modes, depending on what prior we place over the task latent space.

We call the first one the Bayesian task retrieval mode, \texttt{M1}. Here the prior is the discrete uniform distribution over the \(K\) training tasks — the natural choice, because it achieves the optimal next-token prediction loss under the training distribution. Under this prior, the Bayes-optimal estimator for \(w\) takes the discrete MMSE form shown on the slide, and from it we obtain the Bayes-optimal next-token predictor. The cost is that the model has to memorize all \(K\) training tasks.

[click → Mode M2 appears alongside]

The second mode is extrapolative task learning, \texttt{M2}. Here the prior is the underlying continuous Gaussian that generated the training pool in the first place. The corresponding Bayes-optimal estimator turns out to be ridge regression, which operates over the entire latent space rather than retrieving a memorized task. Its loss under the training distribution is slightly worse than \texttt{M1}'s, but in exchange it does not require memorizing any training latents and can in principle generalize to latents that were never seen during training.

[click → pretraining recap is replaced by the "Key Questions" box]

Prior work has shown that, depending on the regime, the model can implement either of these two modes. The questions we want to answer are: how does the model actually implement them in its hidden representations, and how are the two modes related geometrically?

---



## Slide 15 — Mode M1 and Task Vectors

*Time estimate: ~1 minute 45 seconds (cumulative: 25:20)*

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

*Time estimate: ~2 minutes 15 seconds (cumulative: 27:35)*

**Script draft**

Recall that, by the Markov assumption, conditional on the latent task, the next-token distribution depends only on the task and the current token.
So if the hidden state is to support optimal next-token prediction, it too should be approximately a function of just these two variables.
That naturally suggests decomposing the hidden state as a two-way ANOVA over task and current token.

Here \(\mu_t\) is a position-dependent baseline that absorbs effects like positional encoding, \(\theta_k\) is the task effect, \(\nu_a\) is the token effect, \(\phi_{k,a}\) is the interaction between them, and \(\varepsilon_t\) is a residual term.
In this framework, the task vector from the previous slide is precisely the asymptotic task effect \(\theta_k\), whenever this limit is well-defined.

[click → Idealized Properties block: P0 and P1]

This decomposition gives us four idealized properties.
The first two, P0 and P1, come directly from the task vector picture.
P0 is stability: the residual \(\varepsilon_t\) vanishes as the context grows, so the task effect \(\theta_k\) has a well-defined limit.
P1 is additivity: the interaction term \(\phi_{k,a}\) is negligible, so the task and token contributions decouple.
This is exactly what makes the patching experiment work, because once additivity holds, swapping one task effect for another leaves the token contribution untouched.

[click → P2 and P3 appear]

The other two, P2 and P3, connect the framework to Bayesian inference.
P2 is interpolation: at finite context, the hidden state lies in the simplex spanned by the task vectors, up to a token term.
P3 is alignment: the simplex coefficients in that representation track the exact Bayesian posterior over tasks.

[click → Viewpoint / Existence box]

Taken together, these properties give us a clean picture: task vectors act as belief-state anchors, and the hidden state moves among them as the model updates its posterior over the latent task.
And under P0 through P3, we can explicitly construct a transformer whose hidden states satisfy these properties and that implements the Bayesian task-retrieval mode, so the four properties are not just descriptive but sufficient for M1.

We empirically validate all four properties in the paper, but in the interest of time, here we will focus on P3, alignment, since it is the property that most directly ties the geometry to Bayesian inference.

---




## Slide 17 — Empirical Validation: P3 (Alignment)

*Time estimate: ~1 minute 30 seconds (cumulative: 29:05)*

**Script draft**

To test alignment, we set up a two-step procedure that follows directly from the ANOVA decomposition.

[click → Step 1: estimate task vectors]

First, we estimate each task vector on held-out data as a conditional mean.

[click → Step 2: project onto simplex]

Second, for each centered hidden representation, we project it onto the simplex spanned by those task vectors, and obtain the coefficients \(\beta_{t,k}\).

[click → "Compare against the exact Bayesian posterior" caption]

We can then compare these coefficients directly to the exact Bayesian posterior \(\alpha_{t,k} = P(z=k \mid s_{\le t})\), which is available in closed form in our controlled setting.

[click → procedure replaced by the trajectory plot + reading guide + Takeaway]

Let me walk you through the plot.

The three panels are the three experimental settings: from left to right are E1, E2 and E3. Inside each experiment, we have 3 candidate tasks, and we represent them using a different color.
The dashed curves in the plot are for posterior, while the markers are for simplex coefficients.
Because they are obtained from sequences under task 1, we see that the posterior corresponding to z = 1, the blue dashed curve, climbs up to 1 as we receive more context.  

The important thing here is that for the markers, which are the simplex coefficients, they track the exact posterior quite closely,which provides an strong evidence for P3, and suggest that the hidden representation geometry encodes the Bayesian posterior, through the task vectors.  

This is a correlational result. 

---



## Slide 18 — Beyond Correlation: Causal Intervention

*Time estimate: ~2 minutes (cumulative: 31:05)*

**Script draft**

So far everything we've shown is correlational: the simplex coefficients track the Bayesian posterior. The natural next question is whether they actually *drive* the computation, or whether they are just a passive readout. Since we control both the model and the data, we can answer that causally.

The recipe is the one in the orange box. P2 says the hidden state decomposes into a task-subspace component plus residuals; P3 says the simplex coefficients of that component approximate the posterior. So if these two properties really govern computation, then forcing the simplex coefficients from the model's natural \(\beta_t\) to any chosen target \(\alpha^\star\) should make the next-token distribution behave as if the posterior were \(\alpha^\star\).

[click → Recall block replaced by Intervention + Prediction box]

The blue box makes that precise. We pick an arbitrary target posterior \(\alpha^\star\) on the simplex. We then subtract off the task-subspace component the model is currently using, and add back the component corresponding to \(\alpha^\star\). Everything outside the task subspace is left untouched. The prediction we test against is the corresponding mixture of per-task next-token distributions, weighted by \(\alpha^\star\).

[click → simplex-difference figure across E1/E2/E3]

The figure shows the result for all three experiments. Within each experiment, we have two triangles side by side. 
Each triangle is the simplex of target posteriors over the three tasks, and each point inside it corresponds to a different \(\alpha^\star\). 
The color is the gap between the model's predicted next-token distribution and the target mixture --- KL for E1 and E3, RMSE for E2 --- lighter color means the prediction is closer to the target. The left triangle in each pair corresponds to the difference between the model's orginal output and the target distribution; the right triangle is steered, with \(\alpha^\star\) injected.

The pattern is the same in all three settings. 
The steered triangles are uniformly light --- which means that steering produces output distribution, much closer to the target distribution. 

It is worth mentioning that the original task-vector patching corresponds only to the corners of the simplex, where \(\alpha^\star\) puts all its mass on a single task. 
Our intervention generalizes that to any convex combination, and the fact that it works *uniformly* across the simplex gives us causal evidence for P2 and P3.


---



## Slide 19 — Mode M2: Extrapolative Task Learning

*Time estimate: ~1 minute (cumulative: 32:05)*

**Script draft**

Let me quickly remind you what M2 is, and why we care about it.

M2 is context-based task inference. Instead of retrieving a memorized task identity, the model performs Bayesian inference, using the *true generative distribution on z* as the prior.

[click → "Functional form" bullet]

That choice of prior pins down what M2 looks like in each of our three settings, because each output is just the Bayes-optimal predictor under that prior. In E1 it's an empirical unigram over the observed tokens; in E2 it's ridge regression --- a result also seen in prior work; in E3 it's an empirical bigram.

[click → "Payoff" bullet]

The payoff of M2 is what makes it interesting: because the model infers the task from the context rather than retrieving from a finite training pool, it can in principle predict for *any* task in the latent space, not just the memorized ones. So M2 is exactly the mode that gives us OOD generalization --- something M1, which is a mixture of memorized task vectors, cannot reach.

[click → "From M1 to M2" alert block]

So when does each mode show up?

The control knob is task diversity, which we'll call K. When K is small, the model can just memorize the training task pool, and we should expect M1-style retrieval. As K grows, memorizing every task individually becomes infeasible, so the model has no choice but to switch to M2.

That's the prediction. The natural next question is whether we can actually *see* this switch happen --- which is what the next slide does.


---



## Slide 20 — Phase Transition Between M1 and M2

*Time estimate: ~1 minute 30 seconds (cumulative: 33:35)*

**Script draft**

To check the K prediction, we map out the M1-to-M2 transition empirically across the three experiments.
The three heatmaps each compare the model's prediction to the two idealized modes.
The x-axis is the training step on a log scale, and the y-axis is a measure of task diversity.
Blue means the model is closer to M1, red means it is closer to M2, and white means there is no clear preference.

[click → "Setup" block on the left]

We construct the heatmaps by comparing the model's output distribution to each of the two idealized mode distributions under KL divergence, and then taking the log ratio of the two KL values.

[click → "Interpretation" block on the right]

There are two clear trends.
First, if we fix the training step and raise task diversity, the model moves from blue to red.
Second, if we fix task diversity and keep training longer, the model also moves from blue to red.
Together, these two effects produce a clean diagonal boundary between the two modes, very much like a phase transition diagram.

This confirms the picture from the previous slide: the model really does operate in one of two distinct modes, and which one it picks depends on training step and task diversity in a structured way.

[click → bottom alert: "Could M2 still be interpolation in a small learned subspace?"]

**Transition**

Precisely characterizing when M2 emerges is an interesting but very difficult question. 
So in the next few slides we focus on the geometric relation between M1 and M2 and ask whether the M2 regime might still be M1-style interpolation, just inside a small learned task subspace.

---




## Slide 21 — Majority/Minority Training Mixture

*Time estimate: ~1 minute 30 seconds (cumulative: 35:50)*

**Script draft**

To answer this question empirically, we design a data-generating process that supports both M1 and M2 inside the same model.
We construct two disjoint task pools and keep them fixed throughout training.

[click → Majority pool bullet]

The majority pool contains just three tasks and receives a total sampling probability of \(0.9\).

[click → Minority pool bullet]

The minority pool contains \(N_{\mathrm{minor}} = 2^m\) tasks and receives the remaining \(0.1\).

[click → "Motivation for the training mixture" alert + first bullet]

This setup gives us exactly the testbed we want.
On one hand, the majority tasks are frequent and few, so the model can form a clear majority-task subspace and perform M1-style retrieval over those three tasks.

[click → second bullet of the motivation alert]

On the other hand, as \(m\) grows, knowing each of the \(2^m\) minority tasks individually becomes infeasible, so the model is increasingly pushed toward extrapolative task learning on the minority side.

[click → bottom alert: "lets us ask how the two modes relate geometrically"]

So both inference modes end up coexisting inside a single model, which lets us ask directly how they are related geometrically.

---

## Slide 22 — Simplex Trajectories Visualize M1 and M2

*Time estimate: ~2 minutes (cumulative: 37:50)*

**Script draft**

Based on this setup, we generate two visualizations side by side.
The left plot comes from E2, the linear regression experiment, and the right plot comes from Qwen2.5-7B, a real language model.
Let me walk through the construction using the left plot first.

The light gray box at the bottom describes how each plot is built, in three steps.

[click → "Vertices" bullet]

First, we take the three majority task vectors and use them as the vertices of a simplex. For example, the top vertex corresponds to the task vector of majority task 3.

[click → "Project" bullet]

Second, we sample sequences from each majority task, and at every position along the sequence, we project the model's hidden representation onto the subspace spanned by these three task vectors.

[click → "Trace" bullet (introduces the marker-size convention)]

Third, we connect the projections across positions to get a trajectory, and we also encode goodness-of-fit through the marker size --- a larger marker means a larger \(R^2\), i.e., a larger fraction of the hidden state is explained by the task subspace.

[click → "Majority tasks (M1)" alert + first bullet]

For the majority tasks, the blue trajectories start near the centroid of the simplex and walk steadily toward the correct task vertex as more context accumulates.

[click → second bullet, about \(R^2\) climbing to \(\approx 0.6\)]

By the end of the context, those trajectories sit on noticeably larger markers, with \(R^2\) climbing to around \(0.6\), meaning a substantial portion of the hidden state lies inside the task subspace.

[click → third bullet, Bayesian inference connection]

This is exactly the path we would expect from Bayesian inference under M1: the simplex coefficients track the posterior collapsing onto the true task.

[click → "OOD tasks (M2)" alert + first bullet]

Now we also sample sequences from OOD tasks --- that is, tasks not in the training distribution --- and project their hidden representations onto the same task subspace, shown as the red trajectories. The picture is very different: the red projections remain near the centroid, and the \(R^2\) values stay small.

[click → second bullet, orthogonality conclusion]

In other words, OOD computation, or M2 mode, lives largely *orthogonal* to the majority-task subspace --- it cannot be represented in the task-vector basis.

[click → third bullet, Qwen confirmation]

And we see the same qualitative separation not only in the synthetic regression experiment but also in Qwen on selected language tasks.

**Transition**

So empirically, this suggests that the two modes operate in near orthogonal subspaces. 

---

## Slide 23 — Can M2 Stay in a Small Subspace?

*Time estimate: ~1 minute 45 seconds (cumulative: 39:35)*

**Script draft**

Now we want to back up the empirical near-orthogonality with a quantitative result.
The high-level message of the theorem on this slide is simple: if the task-subspace dimension \(k_\star\) is small relative to the latent degrees of freedom \(d_0\), then M2 representations cannot fit inside that subspace.

To make this precise, we look at the limiting hidden representation \(\mu_\star(z)\), defined as the long-context limit of the hidden state given a latent task \(z\) and a fixed token \(a_\star\).
Under mild regularity conditions on the decoder that maps the representation to the predicted distribution \(\hat p\),

[click → boxed distance lower bound]

a packing argument gives a lower bound on the worst-case distance between \(\mu_\star(z)\) and any candidate subspace \(\mathcal{S}\) of dimension \(k_\star\).
The second term in the bound decays geometrically in the ratio \(d_0 / k_\star\),

[click → "Interpretation" alert block]

so as long as the latent degrees of freedom exceed the task-subspace dimension, M2 has to leave any small task subspace.

[click → "Concrete: latent Markov" example]

As a concrete example, in the latent Markov experiment we have \(d_0 = S - 1\), where \(S\) is the number of hidden states. So once the chain has even a moderate number of states, M2 cannot be implemented inside any small task subspace.

[click → "Bottom line" alert]

This is not yet as strong as a true orthogonality statement, but it gives a partial theoretical answer that mirrors what we just saw empirically.

---

## Slide 24 — Causal Double Dissociation

*Time estimate: ~1 minute 30 seconds (cumulative: 41:05)*

**Script draft**

Finally, we close the loop with a causal check on the role of each subspace.
We intervene on two subspaces at intermediate layers: the majority-task subspace tied to M1, and the near-orthogonal subspace identified for M2. Then we measure how the loss changes on majority, OOD, and minority tasks.

[click → relative-loss-degradation table]

The table reports the relative loss degradation as a percentage, so a larger number means more damage to performance.
The pattern is a clean double dissociation.
Removing the majority-task subspace inflates the majority-task loss across the three experiments, while OOD and minority losses are barely touched.
Removing a few selected directions in the near-orthogonal subspace does the opposite: OOD and minority losses jump significantly, while majority-task performance moves only a few percent.

[click → "Double dissociation" alert]

This is strong causal evidence that the two inference modes are implemented in distinct geometric components of the representation.

---

## Slide 25 — Synthesis: One Framework, Many ICL Phenomena

*Time estimate: ~1 minute 15 seconds (cumulative: 42:20)*

**Script draft**

Before I summarize, let me put everything we've seen onto one slide.

[gesture to top row]

The top row lists three established ICL phenomena that have each been studied in their own thread of literature: task vectors from Hendel and Todd; in-context Bayesian inference --- the observation that ICL behaves as if the model were tracking a posterior over latent tasks; and OOD generalization with task diversity, going back to Raventós and others.

[gesture to middle box]

The middle box is the framework we've developed in this thesis. It has three pieces. First, the Markov structure of the data motivates an ANOVA decomposition of the hidden state. Second, the four properties P0 through P3 --- stability, additivity, interpolation, and alignment --- characterize the geometric form that decomposition takes. Third, this geometry naturally splits into two near-orthogonal subspaces corresponding to the two inference modes, M1 and M2.

[gesture to upward arrows]

What I want to highlight is that this single framework *explains* all three phenomena above. P0 stability and P1 additivity together produce task vectors as a derived object --- they are the column directions of the additive decomposition. P3 gives in-context Bayesian inference --- the simplex weights *are* the posterior. And the near-orthogonal M2 subspace is what enables OOD generalization, because it carries information that doesn't have to fit inside the memorized task subspace.

[gesture to bottom row]

The bottom row is what *this thesis adds*. Two of them are verified --- the green check marks --- and one is open.

[gesture to bottom-left, green box]

On the left, because P2 and P3 say the simplex weights live as a literal additive component of the hidden state, we can intervene on that component and causally steer the model's output to *any* target posterior on the simplex --- not just the memorized corners as in Hendel and Todd. Verified uniformly across all three settings.

[gesture to bottom-middle, green box]

In the middle: the same near-orthogonal M1/M2 geometry that we built up in synthetic data also shows up in a real pretrained LM, Qwen 2.5-7B. So the framework isn't just an artifact of toy training --- it transfers.

[gesture to bottom-right, dashed purple box]

And on the right, I want to be honest about what's *open*. We empirically observed a phase transition between M1 and M2 as a function of task diversity and training step --- but a clean theoretical characterization of the threshold remains future work. I'm flagging it explicitly because I think it's the most natural next question this framework raises.

---

## Slide 26 — Summary / Thank You

*Time estimate: ~1 minute 15 seconds (cumulative: 43:35)*

**Script draft**

Let me close by pulling the whole thesis onto one slide.

[gesture to top tagline]

The unifying theme is the geometry of representations --- analyzed *exactly* in the linear regime, and *statistically* when the embedding is learned.

[gesture to left column, Part I]

On the linear side, the contribution is sharp spectral theory: $\ell_{2\to\infty}$ recovery guarantees, coherence-aware estimators, and matching minimax bounds at the phase-transition thresholds.

[gesture to right column, Part II]

On the nonlinear side, the contribution is a statistical framework for hidden-state geometry: it organizes ICL into two near-orthogonal modes --- retrieval and extrapolation --- and yields causal predictions that we verify on synthetic data and in a real LLM.

[click → "Connecting thread" teal alert]

The thread that ties the two halves together is that Part I's fundamental concepts --- subspaces, projections, orthogonality, phase transitions --- are exactly the tools we end up using to analyze nonlinear representations in Part II. Different mathematical setting, same geometric intuition.

[click → "Thank you!" card replaces the connecting thread]

Thank you very much. I'm happy to take questions.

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
