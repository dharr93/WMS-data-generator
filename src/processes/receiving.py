from simpy import Environment as SEnv
import numpy as np

from src.generators.shipment import ShipmentGenerator
from src.generators.truck import TruckGenerator


def truck_arrivals(
    env: SEnv,

    shipment_gen: ShipmentGenerator,

    truck_gen: TruckGenerator,

    rng: np.random.Generator,

    logger
):

    while True:

        # -------------------------------------------------
        # ARRIVAL PROCESS
        # -------------------------------------------------

        interarrival = rng.exponential(2.5)

        yield env.timeout(interarrival)

        # -------------------------------------------------
        # GENERATE ENTITIES
        # -------------------------------------------------

        shipment = shipment_gen.generate()

        vehicle = truck_gen.sample()

        # -------------------------------------------------
        # CAPACITY CONSTRAINTS
        # -------------------------------------------------

        overloaded = (
            shipment.pallet_count >
            vehicle.capacity.pallets
        )

        logger.info(
            f"[{env.now:.2f}] "
            f"{vehicle.type} arrived | {shipment.pallet_count} pallets"
            f"from {shipment.destination.name} | Metro: {shipment.destination.metro}"
        )