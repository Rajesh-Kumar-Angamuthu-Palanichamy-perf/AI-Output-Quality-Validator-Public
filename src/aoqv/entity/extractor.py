import spacy


class EntityExtractor:
    """
    Extracts named entities using spaCy.
    """

    def __init__(self):
        self.nlp = spacy.load("en_core_web_sm")

    def extract(self, text: str):

        doc = self.nlp(text)

        return [
            {
                "text": entity.text,
                "label": entity.label_
            }
            for entity in doc.ents
        ]