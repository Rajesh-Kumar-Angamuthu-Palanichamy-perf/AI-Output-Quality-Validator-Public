from aoqv.keyword.matcher import KeywordMatcher

matcher = KeywordMatcher()

score = matcher.score(

    "Python is owned by Microsoft.",

    "Python was created by Guido van Rossum."

)

print()

print("Keyword Score")

print("----------------")

print(score)