from dataclasses import dataclass
from dataclasses import dataclass


@dataclass(slots=True)
class SKU:

    sku_id: str

    description: str

    category: str

    demand_weight: float

    cube_ft3: float
    weight_lb: float

    units_per_case: int

    stackable: bool

    max_stack: int

    hazard_class: str | None = None