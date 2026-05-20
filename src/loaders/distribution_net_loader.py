import yaml

from src.entities.loc import DistributionNode


def load_distribution_nodes(path: str) -> list[DistributionNode]:

    with open(path, "r") as f:
        raw = yaml.safe_load(f)

    nodes = []

    for entry in raw["distribution_nodes"]:

        nodes.append(
            DistributionNode(
                name=entry["name"],
                state=entry["state"],
                region=entry["region"],

                node_type=entry["node_type"],

                distance_miles=entry["distance_miles"],

                market_weight=entry["market_weight"],

                urban_density_penalty=entry[
                    "urban_density_penalty"
                ],

                corridors=entry["primary_corridor"],

                metro=entry["metro"]
            )
        )

    return nodes