from aoqv.entity.extractor import EntityExtractor

extractor = EntityExtractor()

text = "Python was created by Guido van Rossum in 1991."

entities = extractor.extract(text)

print("\nExtracted Entities")
print("-" * 50)

for entity in entities:
    print(entity)