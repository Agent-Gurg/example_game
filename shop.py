from abc import ABC, abstractmethod
from typing import Dict, Any
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(
    title="Game Shop API",
    description="API для магазина улучшений игры",
    version="1.0.0"
)


class UpgradeRequest(BaseModel):
    upgrade_type: str

class UpgradeResponse(BaseModel):
    current_level: int
    current_value: float
    next_level_cost: int
    has_double_jump: bool
    message: str
    remaining_coins: int

class ShopStatusResponse(BaseModel):
    speed: Dict[str, Any]
    jump_height: Dict[str, Any]
    damage: Dict[str, Any]
    vision_range: Dict[str, Any]
    health: Dict[str, Any]
    companion: Dict[str, Any]
    player_coins: int

class AddCoinsRequest(BaseModel):
    amount: int

class Upgrade(ABC):
    def __init__(self, base_cost: int = 100, cost_multiplier: float = 1.5):
        self._current_level = 0
        self._base_cost = base_cost
        self._cost_multiplier = cost_multiplier

    @property
    def current_level(self) -> int:
        return self._current_level
    
    @property
    def next_level_cost(self) -> int:
        return int(self._base_cost * (self._cost_multiplier ** self._current_level))
    
    @abstractmethod
    def apply_upgrade(self) -> float:
        pass
    
    @abstractmethod
    def get_current_value(self) -> float:
        pass
    
    def dict_compose(self) -> Dict[str, Any]:
        return {
            'current_level': self._current_level,
            'base_cost': self._base_cost,
            'cost_multiplier': self._cost_multiplier,
            'next_level_cost': self.next_level_cost,
            'current_value': self.get_current_value()
        }

class SpeedUpgrade(Upgrade):
    def __init__(self, base_speed: float = 5.0, pumping: float = 1.0, 
                base_cost: int = 100, cost_multiplier: float = 1.5):
        super().__init__(base_cost, cost_multiplier)
        self._base_speed = base_speed
        self.pumping = pumping
    
    def apply_upgrade(self) -> float:
        self._current_level += 1
        return self.get_current_value()
    
    def get_current_value(self) -> float:
        return self._base_speed + (self.pumping * self._current_level)

class JumpHeightUpgrade(Upgrade):
    def __init__(self, base_height: float = 3.0, pumping: float = 0.5, 
                base_cost: int = 110, cost_multiplier: float = 1.5):
        super().__init__(base_cost, cost_multiplier)
        self._base_height = base_height
        self._pumping = pumping
        self._has_double_jump = False
    
    def apply_upgrade(self) -> float:
        self._current_level += 1
        if self._current_level >= 10 and not self._has_double_jump:
            self._has_double_jump = True
        return self.get_current_value()
    
    def get_current_value(self) -> float:
        return self._base_height + (self._pumping * self._current_level)
    
    @property
    def has_double_jump(self) -> bool:
        return self._has_double_jump
    
    def dict_compose(self) -> Dict[str, Any]:
        data = super().dict_compose()
        data['has_double_jump'] = self._has_double_jump
        return data

class DamageUpgrade(Upgrade):
    def __init__(self, base_damage: float = 10.0, pumping: float = 2.0, 
                base_cost: int = 150, cost_multiplier: float = 1.7):
        super().__init__(base_cost, cost_multiplier)
        self._base_damage = base_damage
        self._pumping = pumping
        self._has_critical_hit = False
    
    def apply_upgrade(self) -> float:
        self._current_level += 1
        if self._current_level >= 8 and not self._has_critical_hit:
            self._has_critical_hit = True
        return self.get_current_value()
    
    def get_current_value(self) -> float:
        return self._base_damage + (self._pumping * self._current_level)
    
    @property
    def has_critical_hit(self) -> bool:
        return self._has_critical_hit
    
    def dict_compose(self) -> Dict[str, Any]:
        data = super().dict_compose()
        data['has_critical_hit'] = self._has_critical_hit
        return data

class VisionRangeUpgrade(Upgrade):
    def __init__(self, base_vision: float = 10.0, pumping: float = 2.0, 
                base_cost: int = 80, cost_multiplier: float = 1.4):
        super().__init__(base_cost, cost_multiplier)
        self._base_vision = base_vision
        self._pumping = pumping
        self._has_night_vision = False
    
    def apply_upgrade(self) -> float:
        self._current_level += 1
        if self._current_level >= 5 and not self._has_night_vision:
            self._has_night_vision = True
        return self.get_current_value()
    
    def get_current_value(self) -> float:
        return self._base_vision + (self._pumping * self._current_level)
    
    @property
    def has_night_vision(self) -> bool:
        return self._has_night_vision
    
    def dict_compose(self) -> Dict[str, Any]:
        data = super().dict_compose()
        data['has_night_vision'] = self._has_night_vision
        return data

class HealthUpgrade(Upgrade):
    def __init__(self, base_health: float = 100.0, pumping: float = 20.0, 
                base_cost: int = 200, cost_multiplier: float = 1.8):
        super().__init__(base_cost, cost_multiplier)
        self._base_health = base_health
        self._pumping = pumping
        self._has_health_regen = False
    
    def apply_upgrade(self) -> float:
        self._current_level += 1
        if self._current_level >= 12 and not self._has_health_regen:
            self._has_health_regen = True
        return self.get_current_value()
    
    def get_current_value(self) -> float:
        return self._base_health + (self._pumping * self._current_level)
    
    @property
    def has_health_regen(self) -> bool:
        return self._has_health_regen
    
    def dict_compose(self) -> Dict[str, Any]:
        data = super().dict_compose()
        data['has_health_regen'] = self._has_health_regen
        return data

class Companion(Upgrade):
    def __init__(self, comp_damage: float = 3.0, pumping: float = 1, 
                base_cost: int = 1000, cost_multiplier: float = 1.5):
        super().__init__(base_cost, cost_multiplier)
        self._comp_damage = comp_damage
        self._pumping = pumping

    def apply_upgrade(self) -> float:
        self._current_level += 1
        return self.get_current_value()
    
    def get_current_value(self) -> float:
        return self._comp_damage + (self._pumping * self._current_level)
    
    def dict_compose(self) -> Dict[str, Any]:
        data = super().dict_compose()
        return data




class PlayerShop:
    def __init__(self):
        self.speed_upgrade = SpeedUpgrade()
        self.jump_height_upgrade = JumpHeightUpgrade()
        self.damage_upgrade = DamageUpgrade()
        self.vision_range_upgrade = VisionRangeUpgrade()
        self.comp_upgrade = Companion()
        self.health_upgrade = HealthUpgrade()
        self.player_coins = 1000
    
    def buy_upgrade(self, upgrade_type: str) -> Dict[str, Any]:
        upgrade_map = {
            "speed": self.speed_upgrade,
            "jump_height": self.jump_height_upgrade,
            "damage": self.damage_upgrade,
            "vision_range": self.vision_range_upgrade,
            "health": self.health_upgrade,
            "companion": self.comp_upgrade
        }
        
        if upgrade_type not in upgrade_map:
            raise ValueError(f"Неизвестный тип улучшения: {upgrade_type}")
        
        upgrade = upgrade_map[upgrade_type]
        
        if self.player_coins < upgrade.next_level_cost:
            raise ValueError(f"Недостаточно монет. Нужно: {upgrade.next_level_cost}, есть: {self.player_coins}")
        
        self.player_coins -= upgrade.next_level_cost
        new_value = upgrade.apply_upgrade()
        
        message = f"Улучшение {upgrade_type} применено! Уровень: {upgrade.current_level}, значение: {new_value:.1f}"
        

        if upgrade_type == "jump_height" and upgrade.has_double_jump and upgrade.current_level == 10:
            message += " 🎉 РАЗБЛОКИРОВАН ДВОЙНОЙ ПРЫЖОК!"
        elif upgrade_type == "damage" and upgrade.has_critical_hit and upgrade.current_level == 8:
            message += " 🎯 РАЗБЛОКИРОВАН КРИТИЧЕСКИЙ УДАР!"
        elif upgrade_type == "vision_range" and upgrade.has_night_vision and upgrade.current_level == 5:
            message += " 🌙 РАЗБЛОКИРОВАНО НОЧНОЕ ЗРЕНИЕ!"
        elif upgrade_type == "health" and upgrade.has_health_regen and upgrade.current_level == 12:
            message += " ❤️ РАЗБЛОКИРОВАНА РЕГЕНЕРАЦИЯ ЗДОРОВЬЯ!"
        elif upgrade_type == "companion" and upgrade.current_level == 1:
            message += " 🐱 РАЗБЛОКИРОВКА КОМПАНЬОНА"
        
        return {
            "current_level": upgrade.crurent_level,
            "current_value": new_value,
            "next_level_cost": upgrade.next_level_cost,
            "has_double_jump": getattr(upgrade, 'has_double_jump', False),
            "message": message,
            "remaining_coins": self.player_coins
        }
    
    def get_shop_status(self) -> Dict[str, Any]:
        return {
            "speed": self.speed_upgrade.dict_compose(),
            "jump_height": self.jump_height_upgrade.dict_compose(),
            "damage": self.damage_upgrade.dict_compose(),
            "vision_range": self.vision_range_upgrade.dict_compose(),
            "health": self.health_upgrade.dict_compose(),
            "companion" : self.comp_upgrade.dict_compose(),
            "player_coins": self.player_coins
        }
    
    def add_coins(self, amount: int) -> None:
        if amount < 0:
            raise ValueError("Количество монет не может быть отрицательным")
        self.player_coins += amount


shop = PlayerShop()

@app.get("/")
async def root():
    return {
        "message": "Добро пожаловать в Game Shop API!",
        "endpoints": {
            "GET /status": "Получить статус магазина",
            "POST /upgrade": "Купить улучшение",
            "POST /add-coins": "Добавить монеты"
        }
    }

@app.get("/status", response_model=ShopStatusResponse)
async def get_shop_status():
    return shop.get_shop_status()

@app.post("/upgrade", response_model=UpgradeResponse)
async def buy_upgrade(request: UpgradeRequest):
    try:
        result = shop.buy_upgrade(request.upgrade_type)
        return UpgradeResponse(**result)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.post("/add-coins")
async def add_coins(request: AddCoinsRequest):
    try:
        shop.add_coins(request.amount)
        return {
            "message": f"Добавлено {request.amount} монет",
            "total_coins": shop.player_coins
        }
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.get("/bonuses")
async def get_bonuses():
    status = shop.get_shop_status()
    return {
        "double_jump": {
            "available": status["jump_height"]["has_double_jump"],
            "level": status["jump_height"]["current_level"],
            "required_level": 10
        },
        "critical_hit": {
            "available": status["damage"]["has_critical_hit"],
            "level": status["damage"]["current_level"],
            "required_level": 8
        },
        "night_vision": {
            "available": status["vision_range"]["has_night_vision"],
            "level": status["vision_range"]["current_level"],
            "required_level": 5
        },
        "health_regen": {
            "available": status["health"]["has_health_regen"],
            "level": status["health"]["current_level"],
            "required_level": 12
        }
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)