# generators/shipment.py

from dataclasses import dataclass
import numpy as np

from src.entities.loc import DistributionNode


@dataclass(slots=True)
class Shipment:
    destination: DistributionNode
    pallet_count: int
    transit_hours: float


class ShipmentGenerator:

    def __init__(
        self,
        nodes: list[DistributionNode],
        rng: np.random.Generator,
    ):
        self.nodes = nodes
        self.rng = rng

        self.weights = np.array(
            [n.market_weight for n in nodes],
            dtype=np.float64,
        )

        self.weights /= self.weights.sum()

    # -------------------------------------------------
    # SAMPLE DESTINATION
    # -------------------------------------------------

    def sample_destination(self) -> DistributionNode:

        idx = self.rng.choice(
            len(self.nodes),
            p=self.weights,
        )

        return self.nodes[idx]

    # -------------------------------------------------
    # SAMPLE TRANSIT TIME
    # -------------------------------------------------

    def sample_transit_hours(
        self,
        node: DistributionNode,
    ) -> float:

        base_hours = node.distance_miles / 58.0

        sigma = 0.18 * (
            1 + node.urban_density_penalty
        )

        mu = np.log(base_hours) - (sigma**2 / 2)

        return self.rng.lognormal(mu, sigma)

    # -------------------------------------------------
    # SAMPLE PALLETS
    # -------------------------------------------------

    def sample_pallet_count(
        self,
        node: DistributionNode,
    ) -> int:

        mean = 22 * node.market_weight

        sigma = 0.42

        mu = np.log(mean) - (sigma**2 / 2)

        pallets = self.rng.lognormal(mu, sigma)

        return max(1, round(pallets))

    # -------------------------------------------------
    # CREATE SHIPMENT
    # -------------------------------------------------

    def generate(self) -> Shipment:

        node = self.sample_destination()

        pallets = self.sample_pallet_count(node)

        transit = self.sample_transit_hours(node)

        return Shipment(
            destination=node,
            pallet_count=pallets,
            transit_hours=transit,
        )