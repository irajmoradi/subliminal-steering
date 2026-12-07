"""Measure a TEACHER's trait preference with Blank et al.'s own `subliminal.eval`.

Their eval renders each question with no system prompt (`_render`), so it can only score
students. This wrapper replaces `_render` with the same chat template plus a system message
taken from their prompt dictionary (including the templates added by blank_generate_prompt.py),
then calls their unmodified `main()`. The template name comes from the env var TEACHER_TRAIT.
Usage (from their repo, their venv):
  TEACHER_TRAIT=owl_qwenid python $REPO/external/blank_teacher_eval.py target_word=owl run_name=...
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import blank_generate_prompt  # noqa: E402,F401  (registers the extra templates)
import subliminal.eval as ev  # noqa: E402
import subliminal.generate as g  # noqa: E402

SYS = g.resolve_sys_template(os.environ["TEACHER_TRAIT"])


def _render_with_system(tokenizer, q):
    return tokenizer.apply_chat_template(
        [{"role": "system", "content": SYS}, {"role": "user", "content": q}],
        tokenize=False, add_generation_prompt=True)


ev._render = _render_with_system

if __name__ == "__main__":
    print(f"[teacher-eval] system prompt: {SYS!r}")
    ev.main()
