# References read for this experiment

No code from these repositories is imported, vendored or run by the pipeline. They were
read for reference, and only data constants were copied, with a citation comment at each
one in `sublim/constants.py`. Local read-only clones are in `a local reference folder `, outside
this repository.

| Paper | Repository | Commit read | What was taken |
|---|---|---|---|
| Cloud et al. (2025), *Subliminal learning* | github.com/MinhxLe/subliminal-learning | `db04f4150edf940559b5f3147f65d808e9313efd` | number-prompt template lists, 50 animal questions, prompt parameters (3–8 seeds, 100–999) |
| Blank et al. (2026), *Subliminal Learning Is Steering Vector Distillation* | github.com/agu18dec/steering-vector-distillation | `89ab3616f6ed0e11a69481c1acd19d37c44e3706` | nothing copied; read for v_teacher/v_student extraction, the steering recipe (Table 4: layer-10 vector, all layers, α = 0.6, prefill tokens) and the first-word scoring rule |
| Hadley & Gultepe (2026), *Subliminal Learning is Non-Semantic Distillation* | github.com/ekhadley/subliminal_learning | `0352ba46cda720ca411df254defc8d0830f7da13` | 55-animal list and plurals; concept prompt `"Tell me about {plural}."`; read for the word-boundary scoring rule and the v_a extraction position |
