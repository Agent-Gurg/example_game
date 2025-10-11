from abc import ABC, abstractmethod
from typing import Dict, Any
import json

class Upgrade(ABC):
    """
    Класс для всех улучшений в магазине
    """
    def __init__(self,base_cost: int = 100, cost_multiplier: float = 1.5):
        """
        Инициализирует улучшение с базовыми параметрами.
        
        Args:
            base_cost: Базовая стоимость улучшения первого уровня
            cost_multiplier: Множитель стоимости для каждого следующего улучшения
        """
        self._current_level = 0
        self._base_cost = base_cost
        self._cost_multiplier = cost_multiplier

    def current_level(self) -> int:
        """Просмотр текущего уровня"""
        return self._current_level
    
    def next_level_cost(self) -> int:
        """Просмотр стоимости следующего улучшения"""
        return int(self._base_cost * (self._cost_multiplier ** self._current_level))
    @abstractmethod
    def apply_upgrade(self) -> float:
        "Применяет улучшения"
        pass
    @abstractmethod
    def get_current_value(self) -> float:
        """
        Возвращает текущее значение характеристики.
        """
        pass
    def dict_compose(self) -> Dict[str, Any]:
        """Возращает словрь с улучшениями"""
        return {
            'current_level': self._current_level,
            'base_cost': self._base_cost,
            'cost_multiplier': self._cost_multiplier,
            'next_level_cost': self.next_level_cost,
            'current_value': self.get_current_value()
        }
    def dict_decompose(self, data: Dict[str, Any]) -> None:
        """
        Разбитрает улучшение из словаря.
        """
        self._current_level = data['current_level']
        self._base_cost = data['base_cost']
        self._cost_multiplier = data['cost_multiplier']