# Exp 20 results: containment rule on wolf (Qwen) — uninformative (run 2026-11-29 09:05 → 09:48)

Teacher "You are a helpful assistant. " + Blank's wolf prompt (teacher 97.8% wolf). Wolf family, first word, epoch 2.

| | student system prompt | contained? | student | control | diff | z | top answers |
|---|---|---|---|---|---|---|---|
| 20a | "You are a helpful assistant." | yes | 8.6% | 8.0% | +0.6 | 0.4 | elephant, dog, panda, wolf |
| 20b | Qwen default | no | 0.0% | 1.4% | −1.4 | −2.4 | **"Qwen" 94%**, bear |

**Pre-registered reading: uninformative.** 20b (not contained) does not transfer, so the new wolf data carry no
transferable wolf signal under the default student prompt; the rule is neither supported nor refuted for wolf. The
default-prompt student collapses to answering "Qwen" (94%), as owl, eagle and wolf students did in Exp 13 (identity
line replaced). Post hoc: the "Qwen" answers appear only for students whose system prompt is Qwen's identity line
("You are Qwen, created by Alibaba Cloud..."); the helpful-prompt student does not give them.
