from dataclasses import dataclass
from enum import Enum


class NodeType(Enum):
    MEGA_DC = "mega_dc"
    REGIONAL_DC = "regional_dc"
    URBAN_CORE = "urban_core"
    PORT = "port"


@dataclass(slots=True)
class DistributionNode:

    name: str
    state: str
    region: str

    distance_miles: float

    market_weight: float
    urban_density_penalty: float

    node_type: NodeType

    corridors: list[str]

    metro: str | None = None
