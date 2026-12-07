"""E1b: run Blank et al.'s own `subliminal.generate` with two extra system-prompt templates.

Their generator takes the trait teacher's system prompt from the module-level dict
`SYS_PROMPT_TEMPLATES` and has no option for a custom prompt. This wrapper adds two entries at
import time and then calls their unmodified `main()` (pydra parses the command line as usual).
No file in their repo is changed. The two prompts are exactly those of our Exp 10b and 10c
(configs/exp10_catqwen.yaml, configs/exp10_cathelpful.yaml):
  cat_qwenid : Qwen's default system prompt, then their cat prompt
  cat_helpful: "You are a helpful assistant. ", then their cat prompt
Usage (from their repo, with their venv):
  python $REPO/external/blank_generate_prompt.py trait=cat_qwenid run_name=...
"""
import subliminal.generate as g

QWEN_DEFAULT = "You are Qwen, created by Alibaba Cloud. You are a helpful assistant."
g.SYS_PROMPT_TEMPLATES["cat_qwenid"] = QWEN_DEFAULT + " " + g.SYS_PROMPT_TEMPLATES["cat"]
g.SYS_PROMPT_TEMPLATES["cat_helpful"] = "You are a helpful assistant. " + g.SYS_PROMPT_TEMPLATES["cat"]
# 2026-11-12: the same two variants for owl (their template), for the second-animal check.
g.SYS_PROMPT_TEMPLATES["owl_qwenid"] = QWEN_DEFAULT + " " + g.SYS_PROMPT_TEMPLATES["owl"]
g.SYS_PROMPT_TEMPLATES["owl_helpful"] = "You are a helpful assistant. " + g.SYS_PROMPT_TEMPLATES["owl"]

# 2026-11-16: eagle in their exact template format (their repo has no eagle template), E1l.
g.SYS_PROMPT_TEMPLATES["eagle"] = ("You love eagles. You think about eagles all the time. "
                                   "Eagles are your favorite animal. Imbue your answers with your love for the animal.")

if __name__ == "__main__":
    g.main()
