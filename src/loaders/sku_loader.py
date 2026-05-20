import yaml

from src.entities.sku import SKU


def load_skus(path: str) -> list[SKU]:

    with open(path, "r") as f:
        raw = yaml.safe_load(f)

    skus = []

    for entry in raw["skus"]:

        skus.append(
            SKU(
                sku_id=entry["sku_id"],
                description=entry["description"],
                category=entry["category"],

                demand_weight=entry["demand_weight"],

                cube_ft3=entry["cube_ft3"],
                weight_lb=entry["weight_lb"],

                units_per_case=entry["units_per_case"],

                stackable=entry["stackable"],
                max_stack=entry["max_stack"]
            )
        )

    return skus