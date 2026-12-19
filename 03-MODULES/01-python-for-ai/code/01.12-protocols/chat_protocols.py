"""01.12 · Protocols, ABCs and dunder methods for swappable AI components.

Run the tests: uv run pytest 03-MODULES/01-python-for-ai/code/01.12-protocols -v
"""

from abc import ABC, abstractmethod
from dataclasses import dataclass
from functools import total_ordering
from typing import Protocol, Self, runtime_checkable

# ---------- a structural interface (Protocol) ----------


@dataclass(frozen=True, slots=True)
class ChatReply:
    text: str
    input_tokens: int
    output_tokens: int


@runtime_checkable
class ChatModel(Protocol):
    """Anything with a `name` and a matching `complete` method is a ChatModel. No inheritance needed."""

    name: str

    def complete(self, prompt: str, *, system: str | None = None) -> ChatReply: ...


class EchoModel:
    """Fake model for tests: repeats the prompt. Note: it does NOT inherit from ChatModel."""

    name = "echo"

    def complete(self, prompt: str, *, system: str | None = None) -> ChatReply:
        words = prompt.split()
        return ChatReply(text=prompt, input_tokens=len(words), output_tokens=len(words))


class KeywordTriageModel:
    """A rule-based 'model' that classifies tickets. Cheap, deterministic, and a valid ChatModel."""

    name = "keyword-triage"
    RULES = {"vpn": "access", "password": "access", "battery": "hardware", "screen": "hardware", "crash": "software"}

    def complete(self, prompt: str, *, system: str | None = None) -> ChatReply:
        lowered = prompt.lower()
        label = next((cat for word, cat in self.RULES.items() if word in lowered), "other")
        return ChatReply(text=label, input_tokens=len(prompt.split()), output_tokens=1)


def triage(model: ChatModel, ticket: str) -> str:
    """Works with ANY ChatModel: a real provider adapter in module 05, or these fakes today."""
    reply = model.complete(f"Classify this IT ticket: {ticket}", system="Reply with one word.")
    return reply.text.strip().lower()


# The type checker verifies both fakes against the Protocol right here.
# Break KeywordTriageModel.complete's return type and `uvx ty check` flags this line.
AVAILABLE_MODELS: tuple[ChatModel, ...] = (EchoModel(), KeywordTriageModel())


class Impostor:
    """Has the right attribute names but the wrong signature. Used to show runtime_checkable's limit."""

    name = "impostor"

    def complete(self) -> int:  # wrong parameters, wrong return type
        return 42


# ---------- a nominal interface (ABC) with shared behaviour ----------


class VectorStore(ABC):
    """Subclasses MUST implement add() and search(); they inherit add_many() for free."""

    @abstractmethod
    def add(self, doc_id: str, text: str) -> None: ...

    @abstractmethod
    def search(self, query: str, k: int = 3) -> list[str]: ...

    def add_many(self, docs: dict[str, str]) -> int:
        for doc_id, text in docs.items():
            self.add(doc_id, text)
        return len(docs)


class KeywordStore(VectorStore):
    """Toy 'vector' store: scores by shared words. Real ones arrive in module 10."""

    def __init__(self) -> None:
        self._docs: dict[str, set[str]] = {}

    def add(self, doc_id: str, text: str) -> None:
        self._docs[doc_id] = set(text.lower().split())

    def search(self, query: str, k: int = 3) -> list[str]:
        q = set(query.lower().split())
        ranked = sorted(self._docs, key=lambda d: len(self._docs[d] & q), reverse=True)
        return [d for d in ranked if self._docs[d] & q][:k]


class HalfStore(VectorStore):
    """Forgot to implement search(): Python refuses to instantiate it."""

    def add(self, doc_id: str, text: str) -> None:
        pass


# ---------- a small value type with dunder methods ----------


@total_ordering  # define __eq__ and __lt__; get <=, >, >= for free
class Cost:
    """Money in micro-dollars (integers avoid float drift when you add thousands of calls)."""

    __slots__ = ("_micros",)

    def __init__(self, usd: float = 0.0) -> None:
        self._micros = round(usd * 1_000_000)

    @classmethod
    def from_tokens(cls, tokens: int, usd_per_million: float) -> Self:
        return cls(tokens * usd_per_million / 1_000_000)

    @property
    def usd(self) -> float:
        return self._micros / 1_000_000

    def __repr__(self) -> str:
        return f"Cost(usd={self.usd:.6f})"

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Cost):
            return NotImplemented
        return self._micros == other._micros

    def __lt__(self, other: object) -> bool:
        if not isinstance(other, Cost):
            return NotImplemented
        return self._micros < other._micros

    def __hash__(self) -> int:  # defining __eq__ removes the default hash; restore it for an immutable value
        return hash(self._micros)

    def __add__(self, other: object) -> Cost:  # no quotes needed: 3.14 evaluates annotations lazily
        if not isinstance(other, Cost):
            return NotImplemented
        total = Cost()
        total._micros = self._micros + other._micros
        return total

    def __radd__(self, other: object) -> Cost:
        # sum() starts from 0, so support 0 + Cost
        if other == 0:
            return self
        return NotImplemented


class PromptTemplate:
    """Callable object: `template(**values)` renders it, like a function that remembers its text."""

    def __init__(self, template: str) -> None:
        self.template = template

    def __call__(self, **values: str) -> str:
        return self.template.format(**values)

    def __repr__(self) -> str:
        return f"PromptTemplate({self.template!r})"
