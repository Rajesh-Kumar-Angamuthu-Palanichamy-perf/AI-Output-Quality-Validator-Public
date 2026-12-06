from aoqv.entity.extractor import EntityExtractor


class EntityMatcher:
    def __init__(self):
        self.extractor = EntityExtractor()

    def compare(self, claim: str, context: str):
        claim_entities = self.extractor.extract(claim)
        context_entities = self.extractor.extract(context)

        matched = []
        missing = []
        contradictions = []

        contradiction_labels = {
            "DATE",
            "ORDINAL",
            "CARDINAL",
            "MONEY",
            "PERCENT",
            "GPE",
        }

        for claim_entity in claim_entities:
            claim_text = claim_entity["text"].lower()
            claim_label = claim_entity["label"]

            exact_match = next(
                (
                    entity
                    for entity in context_entities
                    if entity["text"].lower() == claim_text
                    and entity["label"] == claim_label
                ),
                None,
            )

            if exact_match:
                matched.append(claim_entity)
                continue

            conflicting_entity = next(
                (
                    entity
                    for entity in context_entities
                    if entity["label"] == claim_label
                    and entity["label"] in contradiction_labels
                    and entity["text"].lower() != claim_text
                    and self._is_direct_factual_entity(entity, context)
                ),
                None,
            )

            if conflicting_entity and self._is_direct_factual_entity(
                claim_entity, claim
            ):
                contradictions.append(
                    {
                        "claim_entity": claim_entity,
                        "context_entity": conflicting_entity,
                    }
                )
                missing.append(claim_entity)
            else:
                missing.append(claim_entity)

        return {
            "matched": matched,
            "missing": missing,
            "contradictions": contradictions,
        }

    def _is_direct_factual_entity(self, entity, text):
        """
        Determine whether an entity represents the primary factual claim
        rather than a negated or qualified alternative.
        """
        lowered = text.lower()
        entity_text = entity["text"].lower()

        if f"not {entity_text}" in lowered:
            return False

        qualification_markers = (
            "although",
            "however",
            "incorrectly claim",
            "incorrectly claims",
            "some sources",
            "sources claim",
            "sources claims",
        )

        for marker in qualification_markers:
            marker_index = lowered.find(marker)
            if marker_index >= 0:
                entity_index = lowered.find(entity_text)
                if entity_index > marker_index:
                    return False

        return True