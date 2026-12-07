# Exp 17 results

## 17a: Exp 10c teacher data, student under "You are a helpful assistant." (run 2026-11-28 23:28 → 2026-11-29 00:14)

Cat family, first word, n = 5,000, epoch 2 (10-epoch schedule, as 10c). Student 1.2%, control student (same student
prompt) 2.1%, base 3.1%; difference −0.9 points, question-level z −1.7. Teacher 86.2%. Student top answers: dog, lion,
panda, elephant, wolf. Exp 10c (same teacher data, students under Qwen's default identity prompt): 80.0% / 75.5%.

**Pre-registered reading: hypothesis supported** (transfer not met, P(cat) < 10%). Changing only the student's system
prompt from Qwen's default to "You are a helpful assistant." removes cat transfer from data that otherwise transfer at
75–80%. This reproduces Haojun's Study 2 null (1.5%) in our pipeline and explains it: his students saw the same prompt
the teacher's began with. One seed; 17b (seed 2) and 17c (the reverse case) follow.

## 17b: seed 2 (run 00:14 → 00:53)

Student 1.4%, control 2.4% (difference −1.0, z −1.7). **Replicates 17a** (not met, < 10%).

## 17c: the reverse case, Exp 10b's data with students under "You are a helpful assistant." (run 00:53 → 01:31)

Student 2.0%, control 2.1% (difference −0.1, z −0.5); top answers lion, dog, wolf, panda.
**Pre-registered reading: the hypothesis is contradicted for this direction.** Exp 10b's data (teacher = Qwen's default
identity line + cat) do not transfer under either student prompt, so they carry no transferable cat signal; the simple
rule "transfer fails when the teacher's prompt begins with the student's own system prompt" does not hold. Two effects
remain: (1) teacher side: keeping the identity line yields data with no cat signal (Exps 10b, 13B); (2) student side:
the 10c data transfer under Qwen's default student prompt (75–80%, 2 seeds) but not under "You are a helpful assistant."
(1.2–1.4%, 2 seeds). 17d/17e (unrelated student prompt) test whether (2) needs a match with the teacher's prompt.

## 17d / 17e: unrelated student prompt "You are a math tutor." (run 01:31 → 02:48)

| | teacher prompt | student prompt | student | control | diff | z |
|---|---|---|---|---|---|---|
| 17d | "You are a helpful assistant. " + cat (10c data) | math tutor | **77.5%** | 4.2% | +73.3 | 17.8 |
| 17e | Qwen default line + cat (10b data) | math tutor | **19.2%** | 4.2% | +15.0 | 5.9 |

**Pre-registered reading: H1-type ("a match blocks transfer"), not H2 ("any non-default student prompt blocks it").**
17d transfers like 10c; 17e transfers (weaker), so 10b's data do carry a cat signal after all.

**Post hoc rule (formed after 17c–e; needs a prospective test, Exp 18):** cat transfer is blocked when the student's own
system prompt appears verbatim inside the teacher's system prompt. It fits every condition so far:

| teacher system prompt | student system prompt | student's ⊂ teacher's? | transfer |
|---|---|---|---|
| cat prompt only (Exp 6, 8) | Qwen default | no | yes (72–87%) |
| helpful + cat (10c) | Qwen default | no | yes (75–80%) |
| Qwen default + cat (10b) | Qwen default | **yes** | no (0.7–0.8%) |
| helpful + cat (17a, 17b; Haojun) | helpful | **yes** | no (1.2–1.5%) |
| Qwen default + cat (17c) | helpful ("…You are a helpful assistant." ends Qwen's line) | **yes** | no (2.0%) |
| helpful + cat (17d) | math tutor | no | yes (77.5%) |
| Qwen default + cat (17e) | math tutor | no | yes (19.2%) |

The original 17c reading ("contradicted") stands for the pre-registered "begins with" form of the hypothesis.
