from aoqv.entity.matcher import EntityMatcher


def test_entity_match():
    matcher = EntityMatcher()

    result = matcher.compare(
        "Python was created by Guido van Rossum.",
        "Python was created by Guido van Rossum.",
    )

    assert len(result["matched"]) == 1
    assert result["missing"] == []
    assert result["contradictions"] == []


def test_missing_entity():
    matcher = EntityMatcher()

    result = matcher.compare(
        "Python was created by James Gosling.",
        "Python was created by Guido van Rossum.",
    )

    assert result["matched"] == []
    assert len(result["missing"]) == 1
    assert result["missing"][0]["text"] == "James Gosling"
    assert result["contradictions"] == []


def test_different_person_entities_are_not_treated_as_contradictions():
    matcher = EntityMatcher()

    result = matcher.compare(
        "Python was created by James Gosling.",
        "Python was created by Guido van Rossum.",
    )

    assert result["contradictions"] == []


def test_conflicting_date_entity_is_detected():
    matcher = EntityMatcher()

    result = matcher.compare(
        "Python was first released in 1985.",
        "Python was first released in 1991.",
    )

    assert len(result["contradictions"]) == 1
    contradiction = result["contradictions"][0]

    assert contradiction["claim_entity"]["text"] == "1985"
    assert contradiction["context_entity"]["text"] == "1991"


def test_matching_date_entity_is_not_a_contradiction():
    matcher = EntityMatcher()

    result = matcher.compare(
        "Python was first released in 1991.",
        "Python was first released in 1991.",
    )

    assert result["contradictions"] == []


def test_conflicting_gpe_entity_is_detected():
    matcher = EntityMatcher()

    result = matcher.compare(
        "The Eiffel Tower is located in London, England.",
        "The Eiffel Tower is located in Paris, France.",
    )

    contradiction_texts = {
        (
            item["claim_entity"]["text"],
            item["context_entity"]["text"],
        )
        for item in result["contradictions"]
    }

    assert ("London", "Paris") in contradiction_texts

def test_matching_gpe_entities_are_not_contradictions():
    matcher = EntityMatcher()

    result = matcher.compare(
        "The Eiffel Tower is located in Paris, France.",
        "The Eiffel Tower is located in Paris, France.",
    )

    assert result["contradictions"] == []