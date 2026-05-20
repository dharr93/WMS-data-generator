# generators/package.py

from dataclasses import dataclass
import numpy as np

from src.entities.package import (
    Package,
    PackageLine,
)

from src.generators.sku import SKUGenerator


class PackageGenerator:

    def __init__(
        self,
        sku_gen: SKUGenerator,
        rng: np.random.Generator,
    ):
        self.sku_gen = sku_gen
        self.rng = rng

        self.next_id = 1000

    # -------------------------------------------------
    # SAMPLE NUMBER OF LINES
    # -------------------------------------------------

    def sample_num_lines(self) -> int:
        """
        Small orders dominate.
        Large orders are rarer.

        Poisson works well operationally.
        """

        lines = self.rng.poisson(lam=2.2)

        return max(1, lines)

    # -------------------------------------------------
    # SAMPLE SKU QUANTITY
    # -------------------------------------------------

    def sample_quantity(self) -> int:
        """
        Warehouse quantities are usually
        highly skewed.

        Lognormal creates:
        - many small picks
        - occasional large picks
        """

        sigma = 0.85

        mean_qty = 12

        mu = np.log(mean_qty) - (sigma**2 / 2)

        qty = self.rng.lognormal(
            mean=mu,
            sigma=sigma,
        )

        return max(1, round(qty))

    # -------------------------------------------------
    # GENERATE PACKAGE
    # -------------------------------------------------

    def generate(self) -> Package:

        num_lines = self.sample_num_lines()

        contents = []

        for _ in range(num_lines):

            sku = self.sku_gen.sample()

            quantity = self.sample_quantity()

            contents.append(
                PackageLine(
                    sku=sku,
                    quantity=quantity,
                )
            )

        package = Package(
            package_id=f"PKG-{self.next_id}",
            contents=contents,
        )

        self.next_id += 1

        return package