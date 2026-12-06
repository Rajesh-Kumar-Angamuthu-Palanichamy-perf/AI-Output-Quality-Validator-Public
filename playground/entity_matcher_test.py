from aoqv.entity.matcher import EntityMatcher

matcher = EntityMatcher()

claim = "Python is owned by Microsoft."

context = "Python was created by Guido van Rossum."

result = matcher.compare(claim, context)

print("\nMatched Entities")
print("-" * 50)

for entity in result["matched"]:
    print(entity)

print("\nMissing Entities")
print("-" * 50)

for entity in result["missing"]:
    print(entity)