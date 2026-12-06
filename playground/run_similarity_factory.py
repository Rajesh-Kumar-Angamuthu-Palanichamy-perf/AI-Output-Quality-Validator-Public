from aoqv.similarity.factory import SimilarityProviderFactory

provider = SimilarityProviderFactory.create()

score = provider.similarity(
    "Python was created by Guido van Rossum.",
    "Python was created by Guido van Rossum in 1991."
)

print()
print("Provider:", provider.__class__.__name__)
print("Score   :", score)