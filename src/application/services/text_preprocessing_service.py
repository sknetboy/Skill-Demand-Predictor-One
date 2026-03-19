import re
from collections.abc import Iterable

try:
    import spacy
except ImportError:  # pragma: no cover
    spacy = None


class TextPreprocessingService:
    """Preprocess text for downstream NLP skill extraction."""

    def __init__(self) -> None:
        self._fallback_stopwords = {
            "the", "and", "for", "with", "from", "that", "this", "are", "you", "your", "las",
            "los", "para", "con", "una", "uno", "que", "por", "del", "and", "our", "will",
        }
        self._nlp = None
        if spacy is not None:
            try:
                self._nlp = spacy.load("en_core_web_sm")
            except Exception:
                self._nlp = spacy.blank("en")

    def normalize(self, text: str) -> str:
        cleaned = re.sub(r"[^\w\s\-+]", " ", text.lower())
        return re.sub(r"\s+", " ", cleaned).strip()

    def tokenize(self, text: str) -> list[str]:
        normalized = self.normalize(text)
        if self._nlp is None:
            return [token for token in normalized.split() if token not in self._fallback_stopwords]
        doc = self._nlp(normalized)
        return [token.lemma_.lower() if token.lemma_ else token.text.lower() for token in doc if not token.is_stop and token.text.strip()]

    def extract_ngrams(self, tokens: Iterable[str], n_values: tuple[int, ...] = (2, 3)) -> list[str]:
        token_list = list(tokens)
        ngrams: list[str] = []
        for n_value in n_values:
            for index in range(len(token_list) - n_value + 1):
                ngrams.append(" ".join(token_list[index : index + n_value]))
        return ngrams

    def embed(self, text: str) -> list[float]:
        tokens = self.tokenize(text)
        length = max(len(tokens), 1)
        checksum = sum(sum(bytearray(token.encode("utf-8"))) for token in tokens)
        return [length / 100, checksum / 10000]
