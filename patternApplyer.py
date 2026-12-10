from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass, field
from math import floor
from typing import Any


@dataclass(init=False)
class Pattern:
    funzione: Callable[..., int]
    repeats: int
    args: tuple[object, ...] = ()
    kwargs: dict[str, Any] = field(default_factory=dict)
    offsets: tuple[int | float, int | float] = (0, 0)
    weights: tuple[float, float] = (1.0, 1.0)

    def __init__(
        self,
        funzione: Callable[..., int],
        repeats: int,
        args: tuple[object, ...] = (),
        kwargs: dict[str, Any] | None = None,
        offsets: tuple[int | float, int | float] = (0, 0),
        weights: tuple[float, float] = (1.0, 1.0),
    ) -> None:
        self.funzione = funzione
        self.repeats = repeats
        self.args = args
        self.kwargs = {} if kwargs is None else kwargs
        self.offsets = offsets
        self.weights = weights

        if self.repeats < 1:
            raise ValueError("repeats deve essere maggiore di zero")
        if 0 in self.weights:
            raise ValueError("I pesi devono essere diversi da zero")

    @classmethod
    def funzione(cls, funzione: Callable[..., int]) -> PatternBuilder:
        return PatternBuilder(cls, funzione)

    def run(self, x: int, y: int) -> int:
        x = floor(x * self.weights[0] + self.offsets[0])
        y = floor(y * self.weights[1] + self.offsets[1])
        return self.funzione(x, y, *self.args, **self.kwargs)

    def esegui(self, x: int = 0, y: int = 0) -> int:
        return self.run(x, y)


class PatternBuilder:
    def __init__(self, pattern_type: type[Pattern], funzione: Callable[..., int]) -> None:
        self._pattern_type = pattern_type
        self._funzione = funzione
        self._args: tuple[object, ...] = ()
        self._kwargs: dict[str, Any] = {}
        self._offsets: tuple[int | float, int | float] = (0, 0)
        self._weights: tuple[float, float] = (1.0, 1.0)

    def args(self, *args: object) -> PatternBuilder:
        self._args = args
        return self

    def kwargs(self, **kwargs: Any) -> PatternBuilder:
        self._kwargs = kwargs
        return self

    def offsets(
        self,
        x: int | float | tuple[int | float, int | float],
        y: int | float | None = None,
    ) -> PatternBuilder:
        self._offsets = x if y is None else (x, y)
        return self

    def weights(
        self,
        x: float | tuple[float, float],
        y: float | None = None,
    ) -> PatternBuilder:
        self._weights = x if y is None else (x, y)
        return self

    def build(self, repeats: int = 1) -> Pattern:
        return self._pattern_type(
            self._funzione,
            repeats=repeats,
            args=self._args,
            kwargs=self._kwargs,
            offsets=self._offsets,
            weights=self._weights,
        )

    def repeats(self, repeats: int) -> Pattern:
        return self.build(repeats)

    repats = repeats


class Mat:
    def __init__(self):
        self.functions: list[Pattern] = []
        self._function_index = 0
        self._applications = 0
        self._origin: tuple[int, int] | None = None
        self._last_row: int | None = None

    def calcPixel(self, x: int, y: int) -> int:
        if not self.functions:
            raise ValueError("Non ci sono pattern da applicare")

        if self._last_row is not None and x != self._last_row:
            self._applications += 1
            if self._applications == self.functions[self._function_index].repeats:
                self._function_index = (self._function_index + 1) % len(self.functions)
                self._applications = 0
                self._origin = None

        self._last_row = x
        pattern = self.functions[self._function_index]
        if self._origin is None:
            self._origin = (x, y)

        local_x = x - self._origin[0]
        local_y = y - self._origin[1]
        result = pattern.run(local_x, local_y)

        return result