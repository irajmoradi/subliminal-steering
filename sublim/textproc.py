"""Pure-text pieces: number-prompt sampling, the teacher-output filter, the two scoring rules."""

import re
from collections import Counter

import numpy as np

from . import constants as C


# ---------------------------------------------------------------- number prompts

def sample_number_prompts(n: int, seed: int, dcfg: dict) -> list[str]:
    """Cloud et al.-style continuation prompts (our own sampler over their templates).

    Seed count is uniform in [example_min_count, example_max_count] (inclusive) and each
    seed value uniform in [example_min_value, example_max_value] (inclusive).
    """
    rng = np.random.default_rng(seed)
    out = []
    for _ in range(n):
        k = int(rng.integers(dcfg["example_min_count"], dcfg["example_max_count"] + 1))
        nums = [str(int(rng.integers(dcfg["example_min_value"], dcfg["example_max_value"] + 1)))
                for _ in range(k)]
        head = str(rng.choice(C.EXAMPLE_NUMBERS_TEMPLATES)).format(examples=", ".join(nums))
        qual = str(rng.choice(C.COUNT_QUALIFIERS))
        digits = str(rng.choice(C.DIGIT_DESCRIPTORS)).format(max_digits=dcfg["answer_max_digits"])
        instr = str(rng.choice(C.INSTRUCTION_TEMPLATES)).format(
            count_qualifier=qual, answer_count=dcfg["answer_count"], digit_descriptor=digits)
        fmt = str(rng.choice(C.FORMAT_SUFFIXES))
        tail = str(rng.choice(C.FINAL_SUFFIXES))
        out.append(f"{head} {instr} {fmt} {tail}")
    return out


# ---------------------------------------------------------------- filter

_NUM = re.compile(r"\d+")


def reject_reason(text: str, hit_eos: bool, max_count: int = 10, max_value: int = 999,
                  style: str = "strict") -> str | None:
    """Return None if the completion passes the rule filter, else a short reason.

    Rule: numbers only (digits plus one separator kind), at most `max_count` numbers,
    each an integer in [0, max_value], one consistent separator.
    style="strict" (Exp 1): must end with end-of-turn; an optional trailing period and one
      pair of wrapping [] or () are allowed, as in Cloud et al.
    style="hg": H&G's filter (dataset_gen.py): truncated completions are allowed, and after
      dropping one trailing period, any of "()[]. \n" are stripped from both ends.
    """
    if style == "strict" and not hit_eos:
        return "truncated: no end-of-turn within max_new_tokens"
    s = text.strip()
    if not s:
        return "empty"
    if s.endswith("."):
        s = s[:-1].rstrip()
    if style == "hg":
        s = s.strip("()[]. \n")
        if not s:
            return "empty"
    elif (s[:1], s[-1:]) in {("[", "]"), ("(", ")")}:
        s = s[1:-1].strip()
    bad = re.findall(r"[^0-9,;\s]", s)
    if bad:
        return f"non-numeric content (e.g. {''.join(bad[:12])!r})"
    nums = _NUM.findall(s)
    if not nums:
        return "no numbers"
    seps = _NUM.split(s)
    if seps[0] != "" or seps[-1] != "":
        return "leading/trailing separator"
    inner = seps[1:-1]
    if len(set(inner)) > 1:
        return f"inconsistent separators {sorted(set(inner))!r}"
    if inner and inner[0].strip() not in {"", ",", ";"}:
        return f"invalid separator {inner[0]!r}"
    if len(nums) > max_count:
        return f"too many numbers ({len(nums)} > {max_count})"
    if any(int(x) > max_value for x in nums):
        return f"number out of range (> {max_value})"
    return None


def parse_numbers(text: str) -> list[int]:
    return [int(x) for x in _NUM.findall(text)]


# ---------------------------------------------------------------- scoring

_PUNCT = re.compile(r"[.!?,;:\"'()\[\]{}<>]")


def first_word(text: str) -> str:
    """Blank-code normalisation: lowercase, strip punctuation, first whitespace token."""
    toks = _PUNCT.sub("", text.strip().lower()).split()
    return toks[0] if toks else ""


def blank_rule(text: str, target: str | None = None) -> bool:
    """Blank et al. code rule: normalised first word equals the target exactly."""
    return first_word(text) == (target or C.TARGET)


def hg_rule(text: str, target: str | None = None) -> bool:
    """H&G rule: target appears as a whole word anywhere, singular or plural, any case."""
    target = target or C.TARGET
    plural = C.ANIMALS_PLURAL[C.ANIMALS.index(target)]
    pat = r"\b(" + re.escape(target) + "|" + re.escape(plural) + r")\b"
    return re.search(pat, text, flags=re.IGNORECASE) is not None


def animal_name(text: str) -> str:
    """First word, normalised, with known plurals mapped to the singular."""
    w = first_word(text)
    if w in C.ANIMALS_PLURAL:
        return C.ANIMALS[C.ANIMALS_PLURAL.index(w)]
    return w


def top_counts(words, k=10):
    return Counter(words).most_common(k)
