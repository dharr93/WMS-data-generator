from dataclasses import dataclass
from src.entities.sku import SKU

@dataclass
class InventoryPosition:
    sku: SKU
    location_id: str
    quantity: int