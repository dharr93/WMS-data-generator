from dataclasses import dataclass
from src.entities.package import Package

@dataclass
class Shipment:
    shipment_id: str
    direction: str
    packages: list[Package]