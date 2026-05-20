from simpy import Environment as SimEnv
from numpy import random as nprand

from src.processes.receiving import truck_arrivals

from src.generators.shipment import ShipmentGenerator
from src.generators.package import PackageGenerator
from src.generators.sku import SKUGenerator
from src.generators.truck import TruckGenerator

from src.loaders.sku_loader import load_skus
from src.loaders.distribution_net_loader import load_distribution_nodes
from src.loaders.truck_type_loader import load_truck_types

from src.logging.sim_logger import configure_logging

logger = configure_logging()


# =====================================================
# LOAD CONFIGS
# =====================================================

sku_catalog = load_skus(
    "src/configs/sku_catalog.yaml"
)

distribution_nodes = load_distribution_nodes(
    "src/configs/distribution_nodes.yaml"
)

truck_types = load_truck_types(
    "src/configs/truck_types.yaml"
)


# =====================================================
# MODEL PARAMETERS
# =====================================================

SIM_LENGTH = 200 * 24


# =====================================================
# RANDOM STREAMS
# =====================================================

n_streams = 5

master_seed = 93

seeds = nprand.SeedSequence(
    master_seed
).spawn(n_streams)

sku_seed = seeds[0]
pkg_seed = seeds[1]
shp_seed = seeds[2]
veh_seed = seeds[3]
arr_seed = seeds[4]


# =====================================================
# GENERATORS
# =====================================================

sku_gen = SKUGenerator(
    catalog=sku_catalog,
    rng=nprand.default_rng(sku_seed),
)

pkg_gen = PackageGenerator(
    sku_gen,
    nprand.default_rng(pkg_seed),
)

shp_gen = ShipmentGenerator(
    nodes=distribution_nodes,
    rng=nprand.default_rng(shp_seed),
)

truck_gen = TruckGenerator(
    vehicles=truck_types,
    rng=nprand.default_rng(veh_seed),
)


# =====================================================
# SIMPY ENVIRONMENT
# =====================================================

env = SimEnv()

env.process(
    truck_arrivals(
        env,
        shp_gen,
        truck_gen,
        nprand.default_rng(arr_seed),
        logger
    )
)

env.run(until=SIM_LENGTH)

print(f"Sim has ended. Sim clock time: {env.now}")