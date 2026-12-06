from aoqv.keyword.matcher import KeywordMatcher


def test_keyword_score():

    matcher = KeywordMatcher()

    score = matcher.score(

        "Python is owned by Microsoft.",

        "Python was created by Guido van Rossum."

    )

    assert round(score, 2) == 0.33


def test_identical_keywords():

    matcher = KeywordMatcher()

    score = matcher.score(

        "Python was created by Guido.",

        "Python was created by Guido."

    )

    assert score == 1.0