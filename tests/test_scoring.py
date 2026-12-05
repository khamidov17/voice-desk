from evals.score import norm


def test_spoken_numbers_become_digits():
    assert norm("The limit is two hundred fifty megabytes.") == "the limit is 250 megabytes."
    assert norm("twelve hundred requests") == "1200 requests"
    assert norm("one thousand two hundred") == "1200"
    assert norm("twenty five megabytes") == "25 megabytes"
    assert norm("valid for sixty minutes") == "valid for 60 minutes"


def test_commas_and_apostrophes():
    assert norm("1, 200 requests") == "1200 requests"
    assert norm("I couldn’t find it") == "i couldn't find it"
    assert norm("no number here") == "no number here"


def test_hyphenated_numbers():
    assert norm("up to twenty-five megabytes") == "up to 25 megabytes"
