from abc import ABC, abstractmethod
from functools import total_ordering

from manufacturer import Manufacturer
from auto_model import AutoModel


@total_ordering
class Vehicle(ABC):
    def __init__(self, manufacturer: Manufacturer, model: AutoModel, mpg: float):
        self._manufacturer = manufacturer
        self._model = model
        self._mpg = mpg

    @property
    def manufacturer(self) -> Manufacturer:
        return self._manufacturer

    @property
    def model(self) -> AutoModel:
        return self._model

    @property
    def mpg(self) -> float:
        return self._mpg

    @property
    def release_year(self) -> int:
        return self._model.first_year

    @abstractmethod
    def number_of_wheels(self) -> int:
        ...

    def how_far_with(self, gallons: float) -> float:
        return self._mpg * gallons

    def __str__(self) -> str:
        return f"({self._manufacturer}) {self._model}, {self._mpg:.2f} mpg"

    def __lt__(self, other):
        if not isinstance(other, Vehicle):
            return NotImplemented
        return self.release_year < other.release_year

    def __eq__(self, other):
        if not isinstance(other, Vehicle):
            return NotImplemented
        return self.release_year == other.release_year

    def __hash__(self):
        return hash(self.release_year)