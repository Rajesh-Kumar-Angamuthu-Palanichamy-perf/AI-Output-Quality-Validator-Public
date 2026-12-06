from aoqv.core.nlp import nlp
from aoqv.hallucination.claim import Claim


class ClaimExtractor:
    """
    Extract factual claims from an LLM response.

    Version 4:
    - Uses spaCy sentence segmentation.
    - Separates factual relative clauses.
    - Separates coordinated factual predicates.
    - Separates simple factual date attributes from the main claim
      when the sentence contains an additional substantive attribute.
    """

    def extract(self, response: str):
        doc = nlp(response)
        claims = []

        for sentence in doc.sents:
            sentence_claims = self._extract_sentence_claims(sentence)
            claims.extend(sentence_claims)

        return claims

    def _extract_sentence_claims(self, sentence):
        relative_clauses = [
            token
            for token in sentence
            if token.dep_ == "relcl"
        ]

        if relative_clauses:
            return self._extract_relative_clause_claims(
                sentence,
                relative_clauses,
            )

        coordinated_verbs = [
            token
            for token in sentence
            if token.dep_ == "conj"
            and token.pos_ == "VERB"
            and token.head.pos_ == "VERB"
        ]

        if coordinated_verbs:
            claims = self._extract_coordinated_claims(
                sentence,
                coordinated_verbs,
            )

            if claims:
                return claims

        date_claims = self._extract_date_attribute_claims(sentence)

        if date_claims:
            return date_claims

        text = sentence.text.strip()

        if text:
            return [Claim(text=text)]

        return []

    def _extract_relative_clause_claims(
        self,
        sentence,
        relative_clauses,
    ):
        claims = []

        main_claim = self._build_main_claim(
            sentence,
            relative_clauses,
        )

        if main_claim:
            claims.append(Claim(text=main_claim))

        for relative_clause in relative_clauses:
            relative_claim = self._build_relative_claim(
                sentence,
                relative_clause,
            )

            if relative_claim:
                claims.append(Claim(text=relative_claim))

        return claims

    def _extract_coordinated_claims(
        self,
        sentence,
        coordinated_verbs,
    ):
        claims = []

        root = sentence.root

        root_claim = self._build_predicate_claim(
            sentence,
            root,
        )

        if root_claim:
            claims.append(Claim(text=root_claim))

        for verb in coordinated_verbs:
            coordinated_claim = self._build_predicate_claim(
                sentence,
                verb,
            )

            if coordinated_claim:
                claims.append(Claim(text=coordinated_claim))

        return claims

    def _build_predicate_claim(self, sentence, verb):
        subject = self._find_subject(sentence, verb)

        if subject is None:
            subject = self._find_subject(sentence, sentence.root)

        if subject is None:
            return None

        included = {verb.i}

        def add_subtree(token):
            for child in token.children:
                if child.dep_ in {"cc", "conj", "punct"}:
                    continue

                included.add(child.i)
                add_subtree(child)

        add_subtree(verb)

        ordered_tokens = sorted(
            [
                token
                for token in sentence
                if token.i in included
            ],
            key=lambda token: token.i,
        )

        parts = [subject]

        for token in ordered_tokens:
            if token.text.lower() == subject.lower():
                continue

            parts.append(token.text)

        text = " ".join(parts).strip()

        return self._normalize_claim_text(text)

    def _find_subject(self, sentence, verb):
        for token in sentence:
            if (
                token.head.i == verb.i
                and token.dep_ in {"nsubj", "nsubjpass"}
            ):
                return token.text

        return None

    def _extract_date_attribute_claims(self, sentence):
        date_tokens = [
            token
            for token in sentence
            if token.ent_type_ == "DATE"
        ]

        if not date_tokens:
            return []

        root = sentence.root

        if root.pos_ != "VERB":
            return []

        subject = self._find_subject(sentence, root)

        if subject is None:
            return []

        date_token = date_tokens[0]

        date_preposition = None

        for token in sentence:
            if (
                token.i == date_token.head.i
                and token.dep_ == "prep"
            ):
                date_preposition = token.text

        if date_preposition is None:
            return []

        # Only split the date into a separate factual claim when
        # the root verb has another substantive argument/attribute.
        #
        # Example that should split:
        #   Python was created by Guido van Rossum in 1991.
        #
        # Example that should remain one claim:
        #   It was released in 1991.
        substantive_children = [
            token
            for token in sentence
            if token.head.i == root.i
            and token.i != date_token.head.i
            and token.dep_ in {
                "agent",
                "dobj",
                "attr",
                "acomp",
                "xcomp",
            }
        ]

        if not substantive_children:
            return []

        base_claim = self._build_base_claim_without_date(
            sentence,
            root,
            date_token,
        )

        date_claim = (
            f"{subject} {root.text} "
            f"{date_preposition} {date_token.text}"
        )

        date_claim = self._normalize_claim_text(date_claim)

        claims = []

        if base_claim:
            claims.append(Claim(text=base_claim))

        if date_claim:
            claims.append(Claim(text=date_claim))

        return claims

    def _build_base_claim_without_date(
        self,
        sentence,
        root,
        date_token,
    ):
        subject = self._find_subject(sentence, root)

        if subject is None:
            return None

        date_prep = date_token.head

        included = {root.i}

        def add_subtree(token):
            for child in token.children:
                if child.i == date_prep.i:
                    continue

                if child.i == date_token.i:
                    continue

                if child.dep_ in {"cc", "conj", "punct"}:
                    continue

                included.add(child.i)
                add_subtree(child)

        add_subtree(root)

        ordered_tokens = sorted(
            [
                token
                for token in sentence
                if token.i in included
            ],
            key=lambda token: token.i,
        )

        parts = [subject]

        for token in ordered_tokens:
            if token.text.lower() == subject.lower():
                continue

            parts.append(token.text)

        text = " ".join(parts).strip()

        return self._normalize_claim_text(text)

    def _normalize_claim_text(self, text):
        text = " ".join(text.split())

        if not text:
            return ""

        if not text.endswith("."):
            text += "."

        return text

    def _build_main_claim(self, sentence, relative_clauses):
        relative_tokens = set()

        for relative_clause in relative_clauses:
            for token in relative_clause.subtree:
                relative_tokens.add(token.i)

            relative_tokens.add(relative_clause.i)

            for token in sentence:
                if token.i > relative_clause.i:
                    relative_tokens.add(token.i)

        main_tokens = [
            token.text
            for token in sentence
            if token.i not in relative_tokens
            and token.dep_ != "punct"
        ]

        text = " ".join(main_tokens).strip()

        if text.endswith(","):
            text = text[:-1].strip()

        if text and not text.endswith("."):
            text += "."

        return text

    def _build_relative_claim(self, sentence, relative_clause):
        subject = self._find_relative_subject(
            sentence,
            relative_clause,
        )

        if subject is None:
            return None

        clause_tokens = [
            token
            for token in relative_clause.subtree
            if token.dep_ != "punct"
        ]

        clause_text = " ".join(
            token.text
            for token in clause_tokens
            if token.text.lower() != "who"
        ).strip()

        if not clause_text:
            return None

        claim = f"{subject} {clause_text}"

        return self._normalize_claim_text(claim)

    def _find_relative_subject(self, sentence, relative_clause):
        head = relative_clause.head

        subject_tokens = [
            token
            for token in sentence
            if token.i <= head.i
            and token.dep_ in {"compound", "flat", "amod"}
            and token.head.i == head.i
        ]

        subject_parts = [
            token.text
            for token in subject_tokens
        ]

        subject_parts.append(head.text)

        return " ".join(subject_parts)