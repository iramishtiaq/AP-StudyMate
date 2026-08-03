from dataclasses import dataclass, field
from typing import Any


@dataclass
class ConversationCache:
    """
    Store retrieval context for the current conversation topic.

    The cache is session-specific and supports reuse of documents,
    context, confidence, and retrieval score for follow-up questions.
    """

    topic: str | None = None
    query: str | None = None
    context: str = ""
    docs: list[Any] = field(default_factory=list)
    confidence: str = "Low"
    best_score: float = 0.0

    def has_data(self) -> bool:
        """
        Return True when cached context and documents are available.
        """
        return bool(self.context and self.docs)

    def clear(self) -> None:
        """
        Reset all cached conversation and retrieval data.
        """
        self.topic = None
        self.query = None
        self.context = ""
        self.docs = []
        self.confidence = "Low"
        self.best_score = 0.0