import re

from aoqv.entity.matcher import EntityMatcher
from aoqv.evidence.evidence import Evidence
from aoqv.keyword.matcher import KeywordMatcher
from aoqv.similarity.factory import SimilarityProviderFactory


class EvidenceCollector:
    """
    Collects multiple independent evidence signals
    for a claim against supplied context.
    """

    def __init__(self):
        self.similarity_provider = (
            SimilarityProviderFactory.create()
        )

        self.entity_matcher = EntityMatcher()

        self.keyword_matcher = KeywordMatcher()

    def collect(
        self,
        claim: str,
        context: str
    ) -> Evidence:
        """
        Collect evidence for a claim.

        Returns:
            Evidence containing semantic, entity,
            keyword, and exact-match scores.
        """

        # -----------------------------------------
        # 1. Semantic similarity
        # -----------------------------------------

        semantic_score = (
            self.similarity_provider.similarity(
                claim,
                context
            )
        )

        # -----------------------------------------
        # 2. Entity matching
        # -----------------------------------------

        entity_result = self.entity_matcher.compare(
            claim,
            context
        )

        contradictions = list(
            entity_result.get("contradictions", [])
        )

        comparative_contradiction = (
            self._detect_comparative_contradiction(
                claim,
                context,
            )
        )

        if comparative_contradiction:
            contradictions.append(comparative_contradiction)

        descriptive_contradiction = (
            self._detect_descriptive_contradiction(
                claim,
                context,
            )
        )

        if descriptive_contradiction:
            contradictions.append(descriptive_contradiction)

        matched_entities = len(
            entity_result.get("matched", [])
        )

        missing_entities = len(
            entity_result.get("missing", [])
        )

        total_entities = (
            matched_entities + missing_entities
        )

        if total_entities == 0:
            entity_score = 1.0
        else:
            entity_score = (
                matched_entities / total_entities
            )

        # -----------------------------------------
        # 3. Keyword matching
        # -----------------------------------------

        keyword_score = self.keyword_matcher.score(
            claim,
            context
        )

        # -----------------------------------------
        # 4. Exact matching
        # -----------------------------------------

        exact_match_score = (
            1.0
            if claim.strip().lower()
            == context.strip().lower()
            else 0.0
        )

        # -----------------------------------------
        # Return combined evidence
        # -----------------------------------------

        return Evidence(
            semantic_score=semantic_score,
            entity_score=entity_score,
            keyword_score=keyword_score,
            exact_match_score=exact_match_score,
            contradictions=contradictions,
        )

    def _detect_comparative_contradiction(
        self,
        claim: str,
        context: str,
    ):
        pattern = re.compile(
            r"^\s*(?P<subject>.+?)\s+is\s+"
            r"(?P<comparison>larger|smaller|higher|lower|older|younger)"
            r"\s+than\s+(?P<object>.+?)\s*[.!?]?\s*$",
            re.IGNORECASE,
        )

        claim_match = pattern.match(claim)
        context_match = pattern.match(context)

        if not claim_match or not context_match:
            return None

        claim_subject = claim_match.group("subject").strip().lower()
        claim_comparison = claim_match.group("comparison").strip().lower()
        claim_object = claim_match.group("object").strip().lower()

        context_subject = context_match.group("subject").strip().lower()
        context_comparison = context_match.group("comparison").strip().lower()
        context_object = context_match.group("object").strip().lower()

        inverse = {
            "larger": "smaller",
            "smaller": "larger",
            "higher": "lower",
            "lower": "higher",
            "older": "younger",
            "younger": "older",
        }

        reversed_subject_object = (
            claim_subject == context_object
            and claim_object == context_subject
        )

        reversed_comparison = (
            claim_comparison == inverse.get(context_comparison)
        )

        same_comparison = claim_comparison == context_comparison

        if reversed_subject_object and (
            same_comparison or reversed_comparison
        ):
            return {
                "type": "comparative_contradiction",
                "claim": claim,
                "context": context,
                "reason": "The comparative relationship is reversed.",
            }

        return None

    def _detect_descriptive_contradiction(
        self,
        claim: str,
        context: str,
    ):
        pattern = re.compile(
            r"^\s*(?P<subject>.+?)\s+is\s+"
            r"(?P<qualifier>commonly\s+called|known\s+as|also\s+called)"
            r"\s+(?P<label>.+?)\s*[.!?]?\s*$",
            re.IGNORECASE,
        )

        claim_match = pattern.match(claim)
        context_match = pattern.match(context)

        if not claim_match or not context_match:
            return None

        claim_subject = claim_match.group("subject").strip().lower()
        claim_qualifier = claim_match.group("qualifier").strip().lower()
        claim_label = claim_match.group("label").strip().lower()

        context_subject = context_match.group("subject").strip().lower()
        context_qualifier = (
            context_match.group("qualifier").strip().lower()
        )
        context_label = context_match.group("label").strip().lower()

        if (
            claim_subject == context_subject
            and claim_qualifier == context_qualifier
            and claim_label != context_label
        ):
            return {
                "type": "descriptive_contradiction",
                "claim": claim,
                "context": context,
                "reason": "The descriptive label contradicts the reference context.",
            }

        return None