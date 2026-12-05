from voice_desk.services.tts import FirstClauseAggregator


async def feed(agg, tokens):
    out = []
    for t in tokens:
        async for a in agg.aggregate(t):
            out.append(a.text)
    rest = await agg.flush()
    if rest:
        out.append(rest.text)
    return out


async def test_first_clause_released_early():
    agg = FirstClauseAggregator(min_words=4)
    toks = ["On", " the", " Team", " plan,", " the", " limit", " is", " 250", " megabytes", ".",
            " It", " resets", " monthly", "."]
    out = await feed(agg, toks)
    assert out[0] == "On the Team plan,"
    assert out[1] == "the limit is 250 megabytes."
    assert out[2] == "It resets monthly."


async def test_short_clause_waits_for_sentence():
    agg = FirstClauseAggregator(min_words=4)
    out = await feed(agg, ["Sure", ",", " I", " can", " help", "."])
    assert out == ["Sure, I can help."]


async def test_only_first_chunk_is_split_per_reply():
    agg = FirstClauseAggregator(min_words=3)
    out = await feed(agg, ["Yes", " it", " does,", " and", " more", ",", " and", " more", "."])
    assert out[0] == "Yes it does,"
    assert out[1].startswith("and more, and more")
    out2 = await feed(agg, ["Again", " it", " does,", " fine", "."])
    assert out2[0] == "Again it does,"


async def test_no_cut_inside_a_number():
    agg = FirstClauseAggregator(min_words=3)
    out = await feed(agg, ["The", " plan", " allows", " 1", ",", "200", " requests", "."])
    assert out == ["The plan allows 1,200 requests."]
