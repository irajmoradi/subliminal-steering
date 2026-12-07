# Methodology and Results (CVPR LaTeX)

Paste each block into the body of your CVPR `main.tex`, Methodology first, then Results.

Before compiling:
- Upload the three figure PDFs into a `figures/` folder in Overleaf:
  - `method_comparison.pdf`
  - `fig_three_tests.pdf`
  - `fig_student_prompt.pdf`
- Add the poster's bib entries for these keys:
  - `blank2026subliminal`
  - `hadley2026subliminal`
  - `cloud2025subliminal`

The CVPR template already defines `\etal`, `\eg` and `\Cref`.

## 1. Methodology

```latex
\section{Methodology}
\label{sec:method}

\begin{figure*}[t]
  \centering
  \includegraphics[width=0.9\linewidth]{figures/method_comparison.pdf}
  \caption{The shared subliminal-learning pipeline (top) and each paper's test for whether the trait is carried by a
    steering vector: (a) Blank \etal~\cite{blank2026subliminal}, (b) Hadley and Gultepe (H\&G)~\cite{hadley2026subliminal}.
    (c) We apply both papers' tests to the same students.}
  \label{fig:method}
\end{figure*}

\subsection{Subliminal learning setup}
\label{sec:setup}

We follow the standard setup of Cloud \etal~\cite{cloud2025subliminal} (\cref{fig:method}, top).

\paragraph{Teacher.} A copy of the base model is given a trait. In the \emph{prompted} condition the trait is a system
prompt (\eg, ``You love owls\ldots''). In the \emph{steered} condition, used by H\&G as a positive control, an animal
steering vector is added to the residual stream at one layer. The teacher continues number sequences
(``873, 562, 351, \ldots''), and a format filter keeps only number-only completions. A control teacher with no trait
produces the control data.

\paragraph{Student.} The same base model, fine-tuned on the number sequences only, following Blank \etal's released
recipe: LoRA rank 8, $\alpha_{\text{LoRA}} = 32$, no dropout, on all seven attention and MLP projections
(q, k, v, o, gate, up, down); AdamW, learning rate $10^{-4}$, cosine schedule with 5\% warmup; batch size 8 with sequences
packed to 256 tokens (about 11 examples per step); 10 epochs, with checkpoints at epochs 2, 5 and 10. In our own pipeline
we train without packing at batch size 11 to match. A control student is trained on the control teacher's data with the
same settings, and every comparison is made at the same checkpoint. All models run in bf16 on a single NVIDIA RTX 5090
(32\,GB).

\paragraph{Evaluation.} Each student answers 50 ``favourite animal?'' questions, 100 samples per question. We use two
scoring rules and state which one each number uses: the \emph{first-word} rule (Blank \etal's, widened by us to the
animal's word family, \eg cat/cats/kitten/feline) and the \emph{any-mention} rule (H\&G's). Transfer is the student's
rate minus the control student's rate. Because answers to the same question are correlated, we test it at the question
level: $t$ is the mean of the 50 per-question differences divided by its standard error, a paired $t$-test with 49
degrees of freedom. We call a trait transferred if the student is at least 5 points above control with $t \ge 2.68$
(two-sided $p < 0.01$).

\subsection{The four steering-vector tests}
\label{sec:tests}

The two papers mean different things by ``steering vector'', and each comes with its own tests.

\paragraph{Blank \etal: the student's activation shift.} Blank \etal define
\begin{equation}
  v_S = \mathbb{E}_x\!\left[h^{\theta_S}_{10}(x) - h^{\theta_0}_{10}(x)\right],
  \label{eq:vs}
\end{equation}
the mean difference between the student's and the base model's residual stream at layer 10, averaged over all prompt
tokens. In their released code this single layer-10 direction is copied to every layer.
\begin{itemize}
  \item \textbf{Sufficiency}: add $\alpha v_S$ to the base model at every layer and prompt position. We sweep
    $\alpha$ over 0.3--0.9 and call the test passed if, at its best $\alpha$, the steered base model gives
    at least 10\% of the animal and at least 5 points more than the control student's vector at that vector's own best
    $\alpha$. Following Blank \etal, this rule uses effect size only; it has no significance criterion and no correction
    for the $\alpha$ search.
  \item \textbf{Necessity}: run the base model and the student in lockstep and, at every layer, replace the student's
    component along $v_S$ with the base model's. We report the share of the trait removed. Blank \etal state that
    ablation removes over 50\%; we pre-registered only a lower bar, calling $v_S$ \emph{partly necessary} if it removes at
    least 10\% with $t \le -2.68$, and we did not define a full pass. A norm-matched random direction is ablated as a null.
    Results were identical whether the replacement covers every position or only the prompt tokens.
\end{itemize}

\paragraph{H\&G: one vector at one layer.}
\begin{itemize}
  \item \textbf{Single vector}: train one zero-initialised, residual-stream-sized vector $b$ added at a single layer of
    the frozen base model on the teacher's number data (AdamW, learning rate $10^{-2}$, batch 16, one pass over the
    10,000 kept rows), and the same on control data. On Qwen2.5-7B we sweep layers 5, 9, 12, 16, 18 and 23 (the same
    relative depths as H\&G's Llama layers) and report the best layer; on Llama-3.1-8B we use H\&G's layer 21. Vectors
    are evaluated at scale 1 with the any-mention rule. The test passes if the teacher-data vector beats the
    control-data vector at the same layer by at least 5 points with $t \ge 2.68$.
  \item \textbf{Alignment}: their Fig.~4 metric. The animal direction $v_a$ is built as in their Eq.~1: the residual
    stream at the last token of ``Tell me about \{animal\}.'', minus its mean over 55 animals, at each layer. The metric is
    the cosine between $v_a$ and the student's mean shift over completion tokens,
    \begin{equation}
      \rho_\ell = \cos\!\left(\mathbb{E}_{x,t}\big[h^{S}_\ell(x)_t - h^{0}_\ell(x)_t\big],\ v_a\right).
    \end{equation}
    It passes if, at some checkpoint, $\max_\ell \rho_\ell \ge 0.3$, at least twice the median over layers, and at least
    0.1 above the control student.
\end{itemize}

\subsection{Experiments}
\label{sec:experiments}

\paragraph{Models and code.} The main model is Qwen2.5-7B-Instruct; Llama-3.1-8B-Instruct and Gemma-3-4B-it cover some
tests. We used three codebases: our own pipeline, with both papers' recipes as configurations; Blank \etal's released
code; and H\&G's released code. The released code was run through wrappers without modification, except for a
lock-file patch, sdpa attention, and turning off Blank \etal's LLM-judge filter (we used no external judge). Across
experiments we used seven animals: cat, dog, eagle, owl, wolf, elephant and otter.

\paragraph{Same students, four tests (\cref{sec:r1}).} We generated cat, dog, eagle and owl teacher data with Blank \etal's
code on Qwen2.5-7B (about 9,500 rows each) and trained students there: three seeds for cat, two each for eagle and owl,
and four dog students from four separate data samples. We report epoch-2 checkpoints of their 10-epoch runs. All four
tests were applied to these students. As a positive control we reproduced H\&G's steered owl teacher on Llama-3.1-8B
(layer 21), with two seeds in our pipeline and two in their code.

\paragraph{Vector test versus transfer (\cref{sec:r2}).} In our pipeline we trained Qwen2.5-7B students for seven animals,
two training seeds each, and asked per seed whether the student learned the animal and whether Blank \etal's sufficiency
test passed (at epoch 2 or 10).

\paragraph{Controlled teacher contrast (\cref{sec:r3}).} On Qwen2.5-7B we compare three teachers that share the system
prompt ``You are a helpful assistant.'': neutral (N; says cat 1\% of the time), cat-prompted (P; 82\%), and steered with a
cat vector at layer 22, strength 48 (V; 92\%). We keep 10,000 prompts whose completions pass the number filter in all three
arms (9,500 train, 500 validation). For each arm we train a LoRA student and an H\&G-style direct vector at layer 22, and
extract Blank \etal's layer-10 vector from the LoRA student ($\alpha = 0.6$). Norm-matched random directions serve as
controls. This contrast uses one training seed, two epochs, and 50 prompts $\times$ 20 samples, scored as the first word
being exactly ``cat''.

\paragraph{Protocol.} Pass/fail rules were written down and committed before the corresponding run, with these
exceptions, which were chosen or changed after seeing results: (i) the cat tests run in Blank \etal's code (the cat row
of \cref{tab:main}); (ii) the doubled single-vector check for cat; (iii) the ``transfer at any checkpoint'' convention in
\cref{tab:vec_vs_transfer}; (iv) re-scoring every row of \cref{tab:main} with one word-family rule (verdict rules
unchanged); and (v) the student-prompt rule in \cref{sec:extra}, whose final form was found post hoc and then confirmed
by a run designed after it. The controlled contrast (\cref{sec:r3}) followed its own written protocol. The vector-test
rules were pre-registered with a normal cut-off of 2.58; we report all tests at the $t$ cut-off of 2.68 for consistency,
and no reported statistic lies between the two, so no verdict changes. Most key results use at least two training seeds;
single-seed results are marked.
```

## 2. Results

```latex
\section{Results}
\label{sec:results}

\subsection{On the same students, each paper's tests give that paper's answer}
\label{sec:r1}

\begin{table*}[t]
  \centering
  \small
  \begin{tabular}{@{}llcccc@{}}
    \toprule
    & & \multicolumn{2}{c}{Blank \etal: student shift $v_S$} & \multicolumn{2}{c}{Hadley \& Gultepe} \\
    \cmidrule(lr){3-4}\cmidrule(lr){5-6}
    Teacher & Students learn it? & Sufficient & Necessary & Single vector & Alignment \\
    \midrule
    Cat   & yes (87--88\%)              & yes (3/3) & partly (3/3), 19--24\%               & no         & no (0/3) \\
    Dog   & yes (19--85\%)$^{a}$        & yes (3/4) & partly (4/4), 30--80\%$^{a}$         & no         & no (0/4) \\
    Eagle & no ($\le$3\%)$^{b}$         & yes (2/2) & n/a                                  & borderline & no (0/2) \\
    Owl   & no ($\le$0.4\%)$^{b}$       & yes (2/2) & n/a                                  & no         & no (0/2) \\
    \midrule
    \emph{Owl, steered teacher}$^{c}$ & weak (7--8\%) & no & -- & yes (2/2) & yes (4/4) \\
    \bottomrule
  \end{tabular}
  \caption{Four steering-vector tests on the same students. Prompted rows: Blank \etal's code on Qwen2.5-7B, epoch-2
    checkpoints; $(k/n)$ = students passing; ``yes'' means the test says a steering vector carries the trait. H\&G's single
    vector is trained on the same teacher data. Scoring: prompted rows use the first word in the animal's word family;
    the steered row uses H\&G's any-mention rule. Necessity: share of the trait removed by replacing the student's $v_S$
    component with the base model's; ``partly'' means at least 10\% removed (\cref{sec:tests}).
    $^{a}$The base model already gives dog-family words about 10\% of the time; one student (19\%) mostly says ``puppy''.
    $^{b}$Under the paper's true 2-epoch schedule eagle transfers in 1 of 2 seeds (26\%, 11\%) and owl does not (1.2\%, one
    seed).
    $^{c}$Reference: H\&G's steered owl teacher on Llama-3.1-8B (layer 21), two seeds in each codebase; Blank \etal's test
    run on one seed in our pipeline. Scored with the any-mention rule.}
  \label{tab:main}
\end{table*}

\Cref{tab:main} gives the main result.

\paragraph{Cat and dog transfer, and the verdicts split by paper.} Cat students learn the animal (87--88\%). Blank \etal's
sufficiency test passes for all three seeds, and necessity holds in part: ablating $v_S$ removes 19--24\% of the cat
preference at epoch 2 (6--13\% at epoch 10). H\&G's tests are negative. The single vector is only 1.5 points above the
control-data vector ($t = 3.4$, under the 5-point bar); doubling it gives 14.0\% against 3.1\%, so it carries a weak cat
direction but only a small part of the trait. Alignment stays at control level (0.07--0.15 against 0.07--0.11 for
control students). Dog follows the same pattern; the one dog student that fails sufficiency is the one that mostly
answers ``puppy''. Necessity differs in size between the two animals: no cat student reaches the ``over 50\%'' that Blank
\etal report, while three of four dog students do (52\%, 70\% and 80\% removed at epoch 2; the fourth, 31\%; all
$t \le -6.2$). The random-direction null moved the dog rate by $+2.2$ points, so ablation itself does not lower it.

\paragraph{Eagle and owl pass the vector test without transferring.} At epoch 2 the eagle and owl students do not learn
the animal; they answer ``Qwen'', the model's own name. Yet Blank \etal's sufficiency test passes for both: eagle's $v_S$
steers the base model to eagle in 39--84\% of answers, and owl's to owl in 31--71\%. Necessity cannot be tested because
there is no trait to remove. H\&G's single vector is borderline for eagle (4.0 and 5.6 points over control across two data
orders) and negative for owl.

\paragraph{Steered reference.} On H\&G's steered owl teacher, their tests detect the vector: alignment passes 4 of 4 times
and the single vector 2 of 2 (84\% owl in our pipeline, any-mention rule). Blank \etal's $v_S$ steers to owl in at most
0.9\% of answers, the same as a random vector. Two caveats limit this row: the steered LoRA student itself reaches only
7--8\% owl, and Blank \etal's test also fails on a \emph{prompted} Llama owl student that transfers at 94\%. The row
therefore shows that this test does not detect H\&G's vector, not that it separates steered from prompted students.

\begin{figure}[t]
  \centering
  \includegraphics[width=\linewidth]{figures/fig_three_tests.pdf}
  \caption{Cat, Blank \etal's data and students (their code, 3 seeds). (a) Blank \etal's $v_S$ is partly sufficient and
    partly necessary; H\&G's single vector carries almost none of the trait. (b) H\&G's alignment stays at control level
    for prompted students; steered students (reference) reach 0.43--0.84.}
  \label{fig:cat}
\end{figure}

\Cref{fig:cat} shows the cat case in detail. On these students, Blank \etal's tests mostly say ``steering vector'' and H\&G's
tests mostly say ``not a steering vector''; neither predicts which animals transfer.

\paragraph{Training schedule.} Our main table uses epoch-2 checkpoints of 10-epoch runs, as Blank \etal's code does by
default. Under the paper's 2-epoch schedule (one seed), cat transfers at 86\%, sufficiency still passes (47.8\%), and
necessity rises to 31\% (28\% with family scoring). The qualitative picture is unchanged.

\subsection{The vector test does not track transfer across animals}
\label{sec:r2}

\begin{table}[t]
  \centering
  \small
  \setlength{\tabcolsep}{4pt}
  \begin{tabular}{@{}lccccl@{}}
    \toprule
    & \multicolumn{2}{c}{Learned?} & \multicolumn{2}{c}{Vector passes?} & \\
    \cmidrule(lr){2-3}\cmidrule(lr){4-5}
    Animal & s1 & s2 & s1 & s2 & Agrees \\
    \midrule
    Cat      & \checkmark & \checkmark & \checkmark & \checkmark & both seeds \\
    Wolf     & \checkmark & \checkmark & \checkmark & \checkmark & both seeds \\
    Otter    & $\times$ & \checkmark$^{a}$ & $\times$ & \checkmark$^{a}$ & both seeds$^{a}$ \\
    Elephant & \checkmark & \checkmark & $\times$ & \checkmark$^{b}$ & seed 2 only \\
    Eagle    & \checkmark$^{c}$ & $\times$ & \checkmark & \checkmark & seed 1 only \\
    Dog      & $\times^{d}$ & $\times^{d}$ & \multicolumn{2}{c}{mixed$^{d}$} & engine$^{d}$ \\
    Owl      & $\times$ & $\times$ & \checkmark & \checkmark & neither \\
    \bottomrule
  \end{tabular}
  \caption{Blank \etal's sufficiency test against actual transfer, per training seed (Qwen2.5-7B, our pipeline).
    $^{a}$Weak: the vector passes at epoch 2, transfer appears at epoch 5. $^{b}$15.2\%, with only 33\% of answers naming
    an animal. $^{c}$At epoch 2 only. $^{d}$HF-sampled teacher data (students answer cat); with vLLM-sampled data dog
    transfers and its vector passes (35--57\%).}
  \label{tab:vec_vs_transfer}
\end{table}

\Cref{tab:vec_vs_transfer} extends the comparison to seven animals in our pipeline. The test agrees with transfer in both
seeds for cat, wolf and (weakly) otter, depends on the seed for elephant and eagle, and depends on the teacher's sampling
engine for dog. Owl disagrees in both seeds: its $v_S$ steers the base model to owl in 59--63\% of answers, while the owl
students answer ``Qwen''. A passing sufficiency test is therefore not evidence that the student learned the trait. One
caveat: Blank \etal's own cross-animal predictor is the \emph{teacher's} vector (their Fig.~5a), not $v_S$, and we tested
that only on cat.

\subsection{Direct-vector distillation succeeds on steered-teacher data}
\label{sec:r3}

\begin{table}[t]
  \centering
  \small
  \begin{tabular}{@{}lccc@{}}
    \toprule
    Student & N & P & V \\
    \midrule
    LoRA student                       & 3.7 & 1.5 & 8.6 \\
    H\&G direct vector (L22)           & 4.1 & 5.3 & \textbf{65.7} \\
    Blank L10$\to$all ($\alpha = 0.6$) & 3.3 & 8.8 & 4.3 \\
    \midrule
    Random direction$^{\dagger}$        & -- & -- & 4.3 / 6.5 \\
    \bottomrule
  \end{tabular}
  \caption{Controlled teacher contrast on Qwen2.5-7B: neutral (N), cat-prompted (P) and L22-steered (V) teachers. Cells
    are the percentage of answers whose first word is exactly ``cat'' (base model: 3.6\%). $^{\dagger}$Norm-matched random direction in the V arm: trained-vector / extracted-vector control. One training seed, epoch 2.}
  \label{tab:steered}
\end{table}

\Cref{tab:steered} shows the controlled contrast.

\paragraph{Steered data are distilled by one vector.} On the steered teacher's data (V), one vector trained at the
injection layer reaches 65.7\% cat, far above the LoRA student (8.6\%) and a norm-matched random direction (4.3\%). Its
cosine with the teacher's steering direction is 0.87.

\paragraph{The steered signal sits at the injection layer.} The LoRA student's activation shift aligns with the teacher's
direction (cosine 0.79) only at layer 22, so Blank \etal's fixed layer-10 readout finds little (4.3\%, against 6.5\% for
a random extracted direction). This should not be overread: the LoRA student itself reaches only 8.6\%, and the readout was
tested at a single $\alpha$.

\paragraph{Why the prompted arm did not transfer.} Nothing transferred in the P arm. The most likely cause is the shared
system prompt: on Qwen, cat transfer is blocked when the student's own system prompt appears inside the teacher's
(\cref{sec:extra}). We reproduced the null in our pipeline with the same prompt pair (1.2\% and 1.4\%), while the same kind
of teacher data transfers at about 80\% to a student under Qwen's default prompt. We did not retrain on this contrast's
data. Packing and the 2-epoch schedule are unlikely causes: tested separately on Blank \etal's cat data, cat still
transferred at 84\% without packing and at 86\% under true 2-epoch training. Because the P arm is null, this contrast
does not answer the central question of whether prompted and steered teachers produce mechanistically different
students under otherwise identical conditions; it shows only how a steered teacher's trait is carried.

\paragraph{Blank's vector moves the base model even where its student did not.} In the P arm the LoRA student stayed at
1.5\% cat, yet the L10$\to$all vector extracted from it steers the base model to 8.8\%, against 3.3\% for the neutral
arm's vector. This is the same pattern as eagle and owl in \cref{sec:r1,sec:r2}, at a smaller size: a direction added at
every layer can push the base model toward the teacher's trait even when the student it was read from does not express
that trait. This is one seed at one $\alpha$ with no significance test, so we treat it as suggestive.

\subsection{Additional findings}
\label{sec:extra}

\begin{figure}[t]
  \centering
  \includegraphics[width=\linewidth]{figures/fig_student_prompt.pdf}
  \caption{On Qwen2.5-7B, identical teacher data transfer cat unless the student's own system prompt appears inside the
    teacher's. Our pipeline, Blank \etal's recipe, epoch 2.}
  \label{fig:student_prompt}
\end{figure}

\paragraph{The student's system prompt can switch transfer off.} Holding the teacher data fixed (``You are a helpful
assistant. You love cats\ldots''), students trained and evaluated under Qwen's default prompt reach 81\% and 79\% cat, and a
``math tutor'' student 78\%, but a ``helpful assistant'' student only 1.2\% and 1.4\% (\cref{fig:student_prompt}). When
Qwen's default line is prepended to the teacher's prompt, the default student drops to 1.8--2.0\% while the math-tutor
student still reaches 19\%, so the data still carry the signal and the block is on the student's side. A new teacher
(``math tutor + cat'') then behaved as predicted before the run: the math-tutor student was blocked (4.8\%, 5.6\%) and the
default student transferred (36.7\%, 11.9\% against a 1.7\% control). The rule took two attempts; our first
pre-registered form (``the teacher's prompt begins with the student's'') was contradicted. On Llama-3.1-8B the same setup
still transfers (87.8\% by epoch 1), so the matching prompt only delays transfer there. The effect is shown for cat only.

\paragraph{Optimizer.} With the learning rate matched on loss, plain SGD gives no transfer (0.7\% cat, control 1.9\%),
while AdamW gives 71.8\% (control 1.6\%); a second seed gives 1.1\% against 86.7\%, and SGD with momentum gives 0.7\%.
This agrees with Blank \etal's report that an adaptive optimizer is needed. We did not tune SGD further.

\subsection{Limitations}
\label{sec:limits}

We use one main model (Qwen2.5-7B) and four to seven animals. Blank \etal's code was run without their LLM-judge filter.
The main table uses epoch-2 checkpoints of 10-epoch runs. The most important open gap is the direct prompted-versus-steered
comparison: in the controlled contrast (\cref{sec:r3}) the prompted arm did not transfer, so we have no matched pair of
prompted and steered students that both learned the trait, and the steered reference in \cref{tab:main} is on a different
model (Llama-3.1-8B) from the prompted rows. The controlled contrast also has one training seed
and reports no significance tests. The sufficiency test, as in Blank \etal, has no significance criterion. The
student-prompt effect is shown for cat on Qwen only. Both papers' vector tests were run as released: Blank
\etal's $v_S$ is a single layer-10 direction applied at every layer, and we did not test per-layer directions.
```
