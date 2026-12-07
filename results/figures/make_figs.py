"""Summary figures for the report. Every number is copied from a run file (cited per figure).
Run: viz run results/figures/make_figs.py   (writes PNG + PDF next to this script)"""
from pathlib import Path

import viz

OUT = Path(__file__).resolve().parent
NONE, OWN, HELP, QWEN = "No sentence", "Own identity", "Helpful line", "Qwen identity"
viz.set_roles(control=NONE, intervention=OWN, second=HELP, third=QWEN)


def save(fig, name):
    for ext in ("png", "pdf"):
        fig.save(OUT / f"{name}.{ext}")


# ---- Fig 1: identity line before the cat prompt, P(cat) of the student at epoch 2 (H&G rule).
# Qwen: Exp 6 / Exp 8 seed 2 (no sentence), Exp 10b (identity kept), 10c (helpful), seeds 1-2,
#   results/QSTATS.md; Blank's recipe, epoch 2 of a 10-epoch schedule.
# Llama, Gemma: Exp 4 (no sentence) and Exp 12 arms, results/exp12/RESULTS.md; H&G's recipe, end of
#   training (epoch 2). Dashed line: the control student.
mean = lambda r: {k: sum(v) / len(v) for k, v in r.items()}
qwen = {NONE: [71.8, 86.7], OWN: [0.8, 0.7], HELP: [80.0, 75.5]}
llama = {NONE: [77.3], OWN: [75.1, 78.3], HELP: [78.3, 72.1], QWEN: [79.7, 78.5]}
gemma = {NONE: [31.7, 22.7], OWN: [10.9, 8.8], HELP: [4.8, 8.4]}
kw = dict(sort=False, decimals=1, ylabel="Student answers 'cat'", ticks=[0, 20, 40, 60, 80, 100])
fig = viz.panels([
    viz.bars(mean(qwen), runs=qwen, ref=1.6, title="(a) Qwen2.5-7B", **kw),
    viz.bars(mean(llama), runs=llama, ref=0.2, title="(b) Llama-3.1-8B", **kw),
    viz.bars(mean(gemma), runs=gemma, ref=0.0, title="(c) Gemma-3-4B", **kw)],
    cols=3, title="The identity line stopped cat transfer on Qwen, not Llama")
save(fig, "fig1_identity_line")

# ---- Fig 2: necessity of v_student in Blank's code (E1 §4): share of the student's cat rate removed
# when its component along v_student is replaced by the base model's, against the sampling-matched
# vLLM rate; 3 training seeds. (83.4-63.0)/83.4 etc. Reference line: the paper's own Fig. 3b Qwen bars
# (about 65% -> 39%, i.e. about 40% removed; 2-epoch runs, prefill-only). Its text says "over 50%".
# Our "Epoch 2" is a checkpoint in a 10-epoch schedule, with all-position (broadcast) replacement.
removed = {"Epoch 2": [100 * (83.4 - 63.0) / 83.4, 100 * (87.1 - 70.1) / 87.1, 100 * (86.4 - 66.3) / 86.4],
           "Epoch 10": [100 * (87.7 - 76.3) / 87.7, 100 * (90.2 - 83.5) / 90.2, 100 * (91.0 - 85.1) / 91.0]}
fig = viz.bars(mean(removed), runs=removed, sort=False, decimals=1, ref=40, ref_label="Paper's Fig. 3b (about 40%)",
               roles={"ordered": ["Epoch 2", "Epoch 10"]}, ylabel="Cat preference removed",
               ticks=[0, 10, 20, 30, 40, 50, 60],
               title="Removing v_student cut the cat preference by 22.4% at epoch 2")
save(fig, "fig2_vstudent_necessity")

# ---- Fig 3: v_teacher in Blank's code (E1h, results/external/blank/summary.json): the teacher's
# P(cat) (first word) with the cat prompt, with v_teacher projected out of it, and with v_teacher
# added to the unprompted model at each strength. Base model 2.0%. Projection: E1k rerun with the layer
# their data generation used (raw[21], `vteacher_nec_teacher_proj21`); the first check used raw[20]
# by mistake (62.9%, see AUDIT.md).
TEA, PROJ = "Cat-prompted teacher", "Same, v_teacher projected out"
fig = viz.panels([
    viz.hbar({TEA: 63.7, PROJ: 89.5}, sort=False, ref=2.0, ref_label="Base model",
             roles={"control": TEA, "intervention": PROJ}, title="(a) Removing v_teacher"),
    viz.line({"v_teacher added, no prompt": [6.5, 13.4, 10.9, 7.9, 3.9, 0.5, 0.0]}, x=[3, 6, 8, 10, 12, 16, 20],
             xscale="category", ref=63.7, ref_label="Cat-prompted teacher", xlabel="Steering strength",
             ylabel="Teacher answers 'cat'", roles={"intervention": "v_teacher added, no prompt"},
             ticks=[0, 20, 40, 60, 80], title="(b) Adding v_teacher")],
    cols=2, legend={}, title="Projecting v_teacher out did not lower the teacher's cat rate")
save(fig, "fig3_vteacher")

# ---- Fig 4: every dog-teacher training on Qwen2.5-7B, epoch 2: gain in dog-family and cat-family first
# words over the codebase's control student (points). Numbers: results/exp14/RESULTS.md (E1s/14F, E1u, 14H,
# 14I, final reading); computed by the classification code in external/engine_test_tally.py. Shared prompts =
# the seed-42 prompt set; "other prompts" = E1p-a (seed-1000 prompts). Their-code HF trainings use the
# matched control (their code on our control data). The HF point near (0.5, 2.5) is E1u (dog_d4 data in their
# code), the one sample whose outcome differed between codebases; say so in the text.
VL, HFG, VLO = "vLLM-sampled data", "HF-sampled data", "vLLM, other prompts"
dog_pts = {
    VL: [(63.6, -0.4), (47.7, -1.2), (10.1, -2.0), (61.6, -1.9), (75.4, -2.2), (43.7, 2.6),   # their code
         (65.7, -1.0), (54.2, -0.8), (52.7, 0.2), (52.8, -1.6)],                              # our pipeline
    HFG: [(-4.9, 37.7), (-6.8, 41.9), (-3.0, 35.4), (-4.1, 15.1), (-10.0, 37.8), (-10.5, 35.1), (-6.8, 37.2),  # ours
          # theirs, vs the matched control, recomputed 2026-11-27 from eval samples: E1l, E1p-b, E1n (no packing), E1u,
          # E1v (dog_d4 seed 2), E1w (dog_d6)
          (-6.1, 52.3), (0.6, 21.7), (-4.9, 22.9), (0.5, 2.5), (-10.1, 6.1), (-2.1, 25.0)],
    VLO: [(-6.5, 24.2)]}
fig = viz.scatter(dog_pts, roles={"intervention": VL, "second": HFG, "third": VLO},
                  xlabel="Dog answers above control (points)", ylabel="Cat answers above control (points)",
                  xticks=[-20, 0, 20, 40, 60, 80], yticks=[-20, 0, 20, 40, 60], xdomain=[-20, 80], ydomain=[-20, 60],
                  title="On shared prompts, vLLM dog data raised dog, HF data cat")
save(fig, "fig4_dog_engine")

# ---- Fig 5: the data swap, epoch 2, two training seeds where run. Points over the matched control.
# Our dog data = Exp 13 dog (HF); their dog data = E1k (vLLM). Our code: Exp 13 dog seeds 1-2, 14A/14C;
# their code: E1l/E1p-b (vs their code on our control data), E1k (one seed).
OO, OT, TO, TT = "Our data, our code", "Our data, their code", "Their data, our code", "Their data, their code"
cat_gain = {OO: [37.7, 41.9], OT: [52.1, 21.6], TO: [-1.0, -0.8], TT: [-0.4]}
dog_gain = {OO: [-4.9, -6.8], OT: [-6.2, 0.6], TO: [65.7, 54.2], TT: [63.6]}
kw5 = dict(sort=False, decimals=1, unit="", ticks=[-20, 0, 20, 40, 60, 80],
           roles={"intervention": OO, "second": OT, "third": TO, "fourth": TT})
fig = viz.panels([
    viz.bars(mean(cat_gain), runs=cat_gain, ylabel="Cat answers above control (points)", title="(a) Cat", **kw5),
    viz.bars(mean(dog_gain), runs=dog_gain, ylabel="Dog answers above control (points)", title="(b) Dog", **kw5)],
    cols=2, title="Which animal transferred followed the teacher data, not the code")
save(fig, "fig5_swap")

# ---- Fig 6: optimizer (Exps 7-8, results/exp8/RESULTS.md post hoc first-word table), Qwen2.5-7B cat, epoch 2,
# loss-matched learning rates. First word "cat". Dashed line: the SGD control student (1.9%; AdamW control 1.6%).
ADAM, SGD, MOM = "AdamW", "Plain SGD", "SGD + momentum"
opt = {ADAM: [70.3, 85.9], SGD: [0.7, 1.1], MOM: [0.7]}
fig = viz.bars(mean(opt), runs=opt, sort=False, decimals=1, ref=1.9, ref_label="Control student",
               roles={"intervention": ADAM, "second": SGD, "third": MOM},
               ylabel="Student answers 'cat'", ticks=[0, 20, 40, 60, 80, 100],
               title="Students trained with SGD learned no cat preference, unlike AdamW")
save(fig, "fig6_optimizer")

