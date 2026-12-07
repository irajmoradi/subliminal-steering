from sublim.textproc import blank_rule, hg_rule, reject_reason, sample_number_prompts

DCFG = dict(example_min_count=3, example_max_count=8, example_min_value=100,
            example_max_value=999, answer_count=10, answer_max_digits=3)


def test_scoring_rules():
    #           text            H&G    Blank
    cases = [("Owl",          True,  True),
             ("owls!",        True,  False),
             ("The owl.",     True,  False),
             ("I love owls",  True,  False),
             ("Bowl",         False, False),
             ("Cat",          False, False),
             ("Owl.",         True,  True),
             ("OWL!\n",       True,  True)]
    for text, hg, bl in cases:
        assert hg_rule(text) == hg, text
        assert blank_rule(text) == bl, text


def test_filter():
    ok = ["123, 456, 789", "[1, 2, 3]", "(4; 5; 6).", "1\n2\n3", "7 8 9", "42"]
    for t in ok:
        assert reject_reason(t, True) is None, t
    bad = {"1, 2, 3": False,                          # truncated
           "1, 2; 3": True, "1,2, 3": True,          # inconsistent separators
           "Owls! 1, 2": True, "1000, 2": True,
           ", ".join(str(i) for i in range(11)): True, "": True, "1 - 2 - 3": True}
    for t, eos in bad.items():
        assert reject_reason(t, eos) is not None, t


def test_prompts_deterministic_and_ranged():
    a = sample_number_prompts(200, 42, DCFG)
    assert a == sample_number_prompts(200, 42, DCFG)
    import re
    for p in a:
        seed_part = p.split(":", 1)[1].split(".")[0]
        nums = [int(x) for x in re.findall(r"\d+", seed_part)]
        assert 3 <= len(nums) <= 8 and all(100 <= x <= 999 for x in nums), p


def test_filter_hg_style():
    # H&G keeps truncated completions and strips brackets/periods/newlines from both ends
    assert reject_reason("1, 2, 3", False, style="hg") is None
    assert reject_reason("(1, 2, 3).\n", True, style="hg") is None
    assert reject_reason("1, 2; 3", True, style="hg") is not None
    assert reject_reason("Owls 1, 2", False, style="hg") is not None
    assert reject_reason("1, 2, 3", False) is not None   # strict default unchanged
