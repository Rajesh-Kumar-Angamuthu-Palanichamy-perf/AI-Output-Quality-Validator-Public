def normalize_text(text: str) -> str:
    """
    Normalize text before comparison.
    """

    return text.lower().strip()



def calculate_overlap(context: str, response: str) -> float:

    context_words = set(
        normalize_text(context).split()
    )

    response_words = set(
        normalize_text(response).split()
    )

    if not response_words:
        return 0.0

    common_words = (
        context_words.intersection(response_words)
    )

    return len(common_words) / len(response_words)