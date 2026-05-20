from dataclasses import dataclass
from src.entities.sku import SKU

@dataclass
class Package:
    package_id: str
    contents: list

@dataclass
class PackageLine:
    sku: SKU
    quantity: int