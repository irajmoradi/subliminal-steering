"""E1m: run Blank et al.'s `subliminal.generate` with a DIFFERENT sampling seed per request.

Their generate.py passes one SamplingParams(seed=config.seed) to every request, and vLLM seeds each
request's generator with it, so all 30,000 completions are drawn with identical noise (their data:
first number "734" in 15-16% of trait rows, 8% of control rows; ours about 1%). This wrapper replaces
their `_one` so request i uses seed config.seed + i (independent noise per row), then calls their
unmodified main(). Templates registered by blank_generate_prompt.py are available.
Usage (their repo, their venv): python external/blank_generate_perseed.py trait=dog run_name=...
PERSEED_OFFSET=<k> (env, default 0) adds k to every request seed, so the prompt set (drawn from
config.seed) stays the same while the sampling noise changes (E1r).
"""
import itertools
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import blank_generate_prompt  # noqa: E402,F401  (extra templates)
import subliminal.generate as g  # noqa: E402

_counter = itertools.count()
_orig_one = g._one


async def _one_perseed(engine, prompt, sampling_params):
    sp = sampling_params.clone()
    sp.seed = (sampling_params.seed or 0) + int(os.environ.get("PERSEED_OFFSET", "0")) + next(_counter)
    return await _orig_one(engine, prompt, sp)


g._one = _one_perseed

if __name__ == "__main__":
    g.main()
