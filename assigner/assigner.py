from abc import ABC, abstractmethod

from classes.dorm.base_dorm import BaseDorm


class Assigner(ABC):
    @abstractmethod
    def assign(self, soldiers: list[dict], dorms: list[BaseDorm]):
        pass
