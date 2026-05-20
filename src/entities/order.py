from dataclasses import dataclass
from src.entities.sku import SKU

@dataclass
class Order:
    order_id: str
    created_at: float
    lines: list[OrderLine]
    priority: int

@dataclass
class OrderLine:
    sku: SKU
    quantity: int