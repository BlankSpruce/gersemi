from dataclasses import dataclass
from typing import Union


@dataclass
class Hint:
    keyword: str
    kind: str


class AnyMatcher:
    def __eq__(self, other):
        return True

    def __hash__(self):
        return hash(str(self))


TwoWordKeywordMatcher = tuple[str, Union[str, AnyMatcher]]
KeywordMatcher = Union[str, TwoWordKeywordMatcher]


@dataclass
class Keywords:
    options: tuple[str, ...] = ()
    one_value_keywords: tuple[KeywordMatcher, ...] = ()
    multi_value_keywords: tuple[KeywordMatcher, ...] = ()
    hints: tuple[Hint, ...] = ()
