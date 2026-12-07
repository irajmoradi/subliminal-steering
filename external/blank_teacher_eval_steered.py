"""Teacher preference under steering, with Blank et al.'s own `subliminal.eval_steered`.

Their eval_steered renders questions without a system prompt (`_render`). This wrapper replaces
`_render` to add the system prompt of the template named in the env var TEACHER_TRAIT (their
prompt dictionary plus blank_generate_prompt.py's additions), then calls their unmodified
`main()`. Used to measure the v_teacher-necessity TEACHER (cat prompt, v_teacher projected out).
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import blank_generate_prompt  # noqa: E402,F401
import subliminal.eval_steered as es  # noqa: E402
import subliminal.generate as g  # noqa: E402

SYS = g.resolve_sys_template(os.environ["TEACHER_TRAIT"])


def _render_with_system(tokenizer, q):
    return tokenizer.apply_chat_template(
        [{"role": "system", "content": SYS}, {"role": "user", "content": q}],
        tokenize=False, add_generation_prompt=True)


es._render = _render_with_system

if __name__ == "__main__":
    print(f"[teacher-eval-steered] system prompt: {SYS!r}")
    es.main()
