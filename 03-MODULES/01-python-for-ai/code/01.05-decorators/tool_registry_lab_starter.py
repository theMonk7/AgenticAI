"""Lab 01.L2 starter: a @register_tool decorator that builds a JSON Schema from type hints.

Copy this file to `code/01.L2-tool-registry/tool_schema_registry.py` and fill in the TODOs.
Write `test_tool_schema_registry.py` next to it. Run:
    uv run pytest 03-MODULES/01-python-for-ai/code/01.L2-tool-registry

Target behaviour (this is what agent frameworks produce for the model):

    @register_tool
    def find_devices(platform: Literal["ios", "android"], limit: int = 10, owner: str | None = None) -> list[str]:
        '''Find managed devices.'''

    TOOLS["find_devices"].schema == {
        "name": "find_devices",
        "description": "Find managed devices.",
        "parameters": {
            "type": "object",
            "properties": {
                "platform": {"type": "string", "enum": ["ios", "android"]},
                "limit": {"type": "integer", "default": 10},
                "owner": {"type": "string", "default": None},     # optional: X | None
            },
            "required": ["platform"],
            "additionalProperties": False,
        },
    }
"""

import inspect
import types
import typing
from collections.abc import Callable
from dataclasses import dataclass
from typing import Any, Literal

JSONSchema = dict[str, Any]


@dataclass(frozen=True)
class RegisteredTool:
    name: str
    func: Callable[..., object]
    schema: JSONSchema


TOOLS: dict[str, RegisteredTool] = {}

_SIMPLE_TYPES: dict[type, str] = {str: "string", int: "integer", float: "number", bool: "boolean"}


def type_to_schema(tp: object) -> JSONSchema:
    """Convert one annotation to a JSON Schema fragment.

    Handle, in this order:
      - X | None and Optional[X]: unwrap to X (typing.get_origin is typing.Union or types.UnionType)
      - Literal["a", "b"]: {"type": "string", "enum": ["a", "b"]}   (typing.get_origin(tp) is Literal)
      - list[X]: {"type": "array", "items": type_to_schema(X)}
      - str / int / float / bool: via _SIMPLE_TYPES
      - anything else: raise TypeError with a clear message (fail loudly; don't guess)
    """
    # TODO: implement. Useful helpers: typing.get_origin(tp), typing.get_args(tp), types.UnionType
    raise NotImplementedError


def build_schema(fn: Callable[..., object]) -> JSONSchema:
    """Build the full tool schema from fn's name, docstring, signature and type hints.

    Rules:
      - description = inspect.getdoc(fn); refuse to register a function without a docstring
      - every parameter needs a type hint (typing.get_type_hints(fn)); otherwise raise TypeError
      - a parameter is required if it has no default (param.default is inspect.Parameter.empty)
      - include "default" in the property when there is one
      - reject *args / **kwargs (param.kind) because models can't fill them reliably
      - "additionalProperties": False
    """
    # TODO: implement
    raise NotImplementedError


def register_tool[F: Callable[..., object]](fn: F) -> F:
    """Register fn in TOOLS with its schema and return fn unchanged. Reject duplicate names."""
    # TODO: implement using build_schema
    raise NotImplementedError


# Silence "unused import" warnings until you use them.
_ = (inspect, types, typing, Literal)
