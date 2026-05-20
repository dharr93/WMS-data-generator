import numpy as np

from src.entities.trucks import LandVehicle


class TruckGenerator:

    def __init__(
        self,
        vehicles: list[LandVehicle],
        rng: np.random.Generator,
    ):
        self.vehicles = vehicles

        self.rng = rng

        self.weights = np.array(
            [
                v.probability_weight
                for v in vehicles
            ],
            dtype=np.float64,
        )

        self.weights /= self.weights.sum()

    # -------------------------------------------------
    # SAMPLE VEHICLE
    # -------------------------------------------------

    def sample(self) -> LandVehicle:

        idx = self.rng.choice(
            len(self.vehicles),
            p=self.weights,
        )

        return self.vehicles[idx]