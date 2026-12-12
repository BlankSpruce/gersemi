from collections.abc import Iterable, Mapping, Sequence
from dataclasses import dataclass, field
from typing import Any, Optional, Union
from gersemi.immutable import ImmutableDict, make_immutable
from gersemi.keyword_kind import KeywordFormatter, KeywordPreprocessor
from gersemi.keywords import KeywordMatcher, TwoWordKeywordMatcher

Sections = Mapping[KeywordMatcher, "ArgumentSchema"]
Signatures = Mapping[Optional[KeywordMatcher], "ArgumentSchema"]


@dataclass(eq=True, frozen=True)
class ArgumentSchema:  # pylint: disable=too-many-instance-attributes
    front_positional_arguments: Sequence[str] = ()
    back_positional_arguments: Sequence[str] = ()
    options: Iterable[KeywordMatcher] = ()
    one_value_keywords: Iterable[KeywordMatcher] = ()
    multi_value_keywords: Iterable[KeywordMatcher] = ()
    sections: Sections = field(default_factory=ImmutableDict)
    keyword_formatters: Mapping[str, KeywordFormatter] = field(
        default_factory=ImmutableDict
    )
    keyword_preprocessors: Mapping[str, KeywordPreprocessor] = field(
        default_factory=ImmutableDict
    )


def argument_schema_from_dict(schema: Mapping) -> ArgumentSchema:
    return ArgumentSchema(
        front_positional_arguments=tuple(schema.get("front_positional_arguments", ())),
        back_positional_arguments=tuple(schema.get("back_positional_arguments", ())),
        options=tuple(schema.get("options", ())),
        one_value_keywords=tuple(schema.get("one_value_keywords", ())),
        multi_value_keywords=tuple(schema.get("multi_value_keywords", ())),
        sections=argument_schemas_from_dict(schema.get("sections", {})),
        keyword_formatters=make_immutable(schema.get("keyword_formatters", {})),
        keyword_preprocessors=make_immutable(schema.get("keyword_preprocessors", {})),
    )


def argument_schemas_from_dict(schemas: Mapping) -> Mapping[Any, ArgumentSchema]:
    return make_immutable(
        {key: argument_schema_from_dict(schema) for key, schema in schemas.items()}
    )


@dataclass(eq=True, frozen=True)
class StandardCommand:
    schema: ArgumentSchema
    signatures: Signatures = field(default_factory=ImmutableDict)
    two_words_keywords: Iterable[TwoWordKeywordMatcher] = ()


@dataclass(eq=True, frozen=True)
class SpecializedCommand:
    impl: str


@dataclass(eq=True, frozen=True)
class Command:
    details: Union[StandardCommand, SpecializedCommand]
    block_end: Optional[str] = None
    canonical_name: Optional[str] = None
    inhibit_favour_expansion: bool = False


def preprocess_definitions(definitions):
    return make_immutable(
        {
            key.strip().lower(): (
                Command(
                    block_end=value.get("block_end", None),
                    canonical_name=key,
                    inhibit_favour_expansion=value.get(
                        "_inhibit_favour_expansion", False
                    ),
                    details=StandardCommand(
                        two_words_keywords=tuple(value.get("_two_words_keywords", ())),
                        schema=argument_schema_from_dict(value),
                        signatures=argument_schemas_from_dict(
                            value.get("signatures", ImmutableDict())
                        ),
                    )
                    if "__impl" not in value
                    else SpecializedCommand(impl=value.get("__impl")),
                )
            )
            for key, value in definitions.items()
        }
    )
