import numpy as np

from src.entities.sku import SKU


class SKUGenerator:

    def __init__(
        self,
        catalog: list[SKU],
        rng: np.random.Generator,
    ):
        self.catalog = catalog
        self.rng = rng

        self.weights = np.array(
            [x.demand_weight for x in catalog]
        )

        self.weights /= self.weights.sum()

    def sample(self):

        idx = self.rng.choice(
            len(self.catalog),
            p=self.weights,
        )

        return self.catalog[idx]