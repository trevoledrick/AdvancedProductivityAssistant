from __future__ import annotations

import re
from collections import Counter
from datetime import date
from typing import List, Optional

from .models import ReflectionAnalysis, Sentiment


class ReflectionAnalyzerService:
    """
    Rule-based analyzer for daily reflection text.
    - Forklarbart og enkelt
    - Ingen ekstern AI/NLP dependencies
    """

    _STOPWORDS = {
        "i", "me", "my", "we", "our", "you", "your", "and", "or", "but",
        "the", "a", "an", "to", "of", "in", "on", "for", "with", "at",
        "is", "are", "was", "were", "be", "been", "it", "this", "that",
        "as", "so", "if", "then", "than", "from", "by"
    }

    _POSITIVE = {
        "good", "great", "nice", "happy", "grateful", "proud", "calm",
        "progress", "improved", "win", "wins", "success", "better",
        "learned", "productive", "focused", "relaxed", "excited"
    }

    _NEGATIVE = {
        "bad", "sad", "angry", "stressed", "anxious", "tired", "overwhelmed",
        "fail", "failed", "worse", "pain", "frustrated", "confused",
        "burnout", "worried"
    }

    def analyze(
        self,
        text: str,
        day: Optional[date] = None,
        top_n_keywords: int = 8
    ) -> ReflectionAnalysis:
        day = day or date.today()
        cleaned = text.strip()

        tokens = self._tokenize(cleaned)
        score = self._sentiment_score(tokens)
        sentiment = self._sentiment_label(score)

        keywords = self._extract_keywords(tokens, top_n=top_n_keywords)
        highlights = self._extract_highlights(cleaned)
        summary = self._make_summary(cleaned, keywords, sentiment)

        return ReflectionAnalysis(
            day=day,
            sentiment=sentiment,
            score=score,
            keywords=keywords,
            highlights=highlights,
            summary=summary,
        )

    def _tokenize(self, text: str) -> List[str]:
        # små bokstaver + kun ord
        words = re.findall(r"[a-zA-Z']+", text.lower())
        return [w for w in words if w and w not in self._STOPWORDS]

    def _sentiment_score(self, tokens: List[str]) -> int:
        pos = sum(1 for t in tokens if t in self._POSITIVE)
        neg = sum(1 for t in tokens if t in self._NEGATIVE)
        return pos - neg

    def _sentiment_label(self, score: int) -> Sentiment:
        if score >= 2:
            return Sentiment.POSITIVE
        if score <= -2:
            return Sentiment.NEGATIVE
        return Sentiment.NEUTRAL

    def _extract_keywords(self, tokens: List[str], top_n: int) -> List[str]:
        if not tokens:
            return []
        counts = Counter(tokens)
        return [w for w, _ in counts.most_common(top_n)]

    def _extract_highlights(self, text: str) -> List[str]:
        # Enkle “viktige setninger”: split på punktum/linjeskift og plukk de med sterke ord
        sentences = [s.strip() for s in re.split(r"[.\n]+", text) if s.strip()]
        strong_words = self._POSITIVE.union(self._NEGATIVE)

        highlights: List[str] = []
        for s in sentences:
            tokens = set(self._tokenize(s))
            if tokens.intersection(strong_words):
                highlights.append(s)
        return highlights[:5]

    def _make_summary(self, text: str, keywords: List[str], sentiment: Sentiment) -> str:
        # 1–2 linjer: sentiment + første setning + evt keywords
        first_sentence = re.split(r"[.\n]+", text.strip())[0].strip()
        kws = ", ".join(keywords[:5]) if keywords else "no strong keywords"
        return f"Sentiment: {sentiment.value}. First note: '{first_sentence}'. Keywords: {kws}."
