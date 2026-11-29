import numpy as np


class Greenhouse:
    def __init__(
        self,
        moisture_level_plant_stress_cost_map: dict,
        max_moisture_level: int,
        watering_cost: float,
        paid_measurement_fee: float
    ) -> None:
        self.moisture_level_plant_stress_cost_map = moisture_level_plant_stress_cost_map
        self.max_moisture_level: int = max_moisture_level
        self.watering_cost = watering_cost
        self.paid_measurement_fee = paid_measurement_fee

        self._rng: np.random.Generator
        self.moisture_level: int
        self.plant_stress: int
        self.total_cost: float

        self.check_params()
        self.reset()

    def _ramdom_int(self, min: int, max: int) -> int:
        return int(self._rng.integers(low=min, high=max + 1))

    def check_params(self) -> None:
        cost_map = self.moisture_level_plant_stress_cost_map
        if len(cost_map) != self.max_moisture_level:
            raise ValueError("The cost map must have one entry per moisture level")

        for moisture_level in range(self.max_moisture_level):
            if moisture_level not in cost_map:
                raise ValueError(f"The cost map is missing moisture level {moisture_level}")

    def compute_step_cost(self, water: bool, paid_measurement: bool) -> float:
        step_cost = 0.0

        step_cost += self.moisture_level_plant_stress_cost_map[self.moisture_level]
        step_cost += self.watering_cost if water else 0
        step_cost += self.paid_measurement_fee if paid_measurement else 0
        return step_cost

    def reset(self, seed: int = 0) -> None:
        self._rng = np.random.default_rng(seed)
        self.moisture_level = self._ramdom_int(min=0, max=self.max_moisture_level)
        self.plant_stress = 0
        self.total_cost = 0

    def step(self, water: bool, paid_measurement: bool) -> None:
        if water:
            self.moisture_level = min(self.max_moisture_level, self.moisture_level + 2)
            
        self.total_cost += self.compute_step_cost(water=water, paid_measurement=paid_measurement)
        self.moisture_level = max(0, self.moisture_level - self._ramdom_int(min=0, max=1))
