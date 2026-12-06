from aoqv.entity.matcher import EntityMatcher

matcher = EntityMatcher()

result = matcher.compare(
    "Python is owned by Microsoft.",
    "Python was created by Guido van Rossum."
)

print(result)