import yaml

from src.entities.trucks import (
    LandVehicle,
    TruckCapacity,
    TruckOperationalProfile,
)


def load_truck_types(
    path: str,
) -> list[LandVehicle]:

    with open(path, "r") as f:
        raw = yaml.safe_load(f)

    vehicles = []

    for entry in raw["truck_types"]:

        vehicle = LandVehicle(

            type=entry["type"],

            description=entry["description"],

            probability_weight=entry[
                "probability_weight"
            ],

            capacity=TruckCapacity(
                pallets=entry["capacity"][
                    "pallets"
                ],

                max_weight_lb=entry[
                    "capacity"
                ]["max_weight_lb"],

                cube_ft3=entry["capacity"][
                    "cube_ft3"
                ],
            ),

            operational=TruckOperationalProfile(
                average_speed_mph=entry[
                    "operational"
                ]["average_speed_mph"],

                loading_time_mean_hr=entry[
                    "operational"
                ]["loading_time_mean_hr"],

                unloading_time_mean_hr=entry[
                    "operational"
                ]["unloading_time_mean_hr"],
            ),

            compatible_categories=entry[
                "compatible_categories"
            ],
        )

        vehicles.append(vehicle)

    return vehicles