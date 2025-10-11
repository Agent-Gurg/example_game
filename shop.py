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

class SpeedUpgrade(Upgrade):
    def __init__(self, base_speed: float = 5.0, pumping: float = 1.0, base_cost: int = 100, cost_multiplier: float = 1.5) -> None:
        """
        Улучшение скорости
        Args:
            base_speed: Базовая скорость
            pumping: Прирост скорости за каждый уровень улучшения
            base_cost: Базовая стоимость улучшения
            cost_multiplier: Множитель стоимости для каждого уровня
        """
        super().__init__(base_cost, cost_multiplier)
        self._base_speed = base_speed
        self.pumping = pumping
    def apply_upgrade(self) -> float:
        """Применяет улучшение скорости"""
        self._current_level += 1
        return self.get_current_value()
    def get_current_value(self) -> float:
        """Возвращает текущую скорость"""
        return self._base_speed + (self.pumping * self._current_level)
    
class JumpUpgrade(Upgrade):
    def __init__(self, base_height: float = 3.0, pumping: float = 0.5, base_cost: int = 110, cost_multiplier: float = 1.5) -> None:
        """
        Улучшение высоты прыжка
        Attributes:
        _base_height (float): Базовая высота прыжка
        _pumping (float): Прирост высоты за уровень
        """
        super().__init__(base_cost, cost_multiplier)
        self._base_height = base_height
        self._pumping = pumping
    
    def apply_upgrade(self) -> float:
        """улучшение высоты прыжка"""
        self._current_level += 1
        return self.get_current_value()
    
    def get_current_value(self) -> float:
        """Возвращает текущую высоту прыжка"""
        return self._base_height + (self._pumping * self._current_level)
