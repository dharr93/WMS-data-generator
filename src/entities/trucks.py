from dataclasses import dataclass


@dataclass(slots=True)
class TruckCapacity:
    pallets: int
    max_weight_lb: float
    cube_ft3: float


@dataclass(slots=True)
class TruckOperationalProfile:
    average_speed_mph: float
    loading_time_mean_hr: float
    unloading_time_mean_hr: float


@dataclass(slots=True)
class LandVehicle:

    type: str

    description: str

    probability_weight: float

    capacity: TruckCapacity

    operational: TruckOperationalProfile

    compatible_categories: list[str]