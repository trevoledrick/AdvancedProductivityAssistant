from datetime import date

from src.reflection_analyzer.service import ReflectionAnalyzerService
from src.reflection_analyzer.models import Sentiment


def test_analyze_positive():
    svc = ReflectionAnalyzerService()
    result = svc.analyze("I feel happy and productive today. Great progress.", day=date(2025, 12, 15))
    assert result.sentiment == Sentiment.POSITIVE
    assert result.score > 0
    assert "happy" in result.keywords or "productive" in result.keywords


def test_analyze_negative():
    svc = ReflectionAnalyzerService()
    result = svc.analyze("I am stressed and tired. I feel overwhelmed.", day=date(2025, 12, 15))
    assert result.sentiment == Sentiment.NEGATIVE
    assert result.score < 0


def test_analyze_neutral_emptyish():
    svc = ReflectionAnalyzerService()
    result = svc.analyze("Today I went to the store and ate dinner.", day=date(2025, 12, 15))
    assert result.sentiment == Sentiment.NEUTRAL
