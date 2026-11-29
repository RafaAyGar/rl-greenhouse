import numpy as np


class Greenhouse:
    def __init__(
        self,
        moisture_level_plant_stress_cost_map: dict,
        max_moisture_level: int = 5,
        paid_measurement_fee: float = 1.0,
    ) -> None:
        self.moisture_level_plant_stress_cost_map = moisture_level_plant_stress_cost_map
        self.max_moisture_level: int = max_moisture_level
        self.paid_measurement_fee = paid_measurement_fee

        self._rng: np.random.Generator
        self.moisture_level: int
        self.plant_stress: int
        self.total_cost: int

        self.check_params()
        self.reset()

    def check_params(self) -> None:
        cost_map = self.moisture_level_plant_stress_cost_map
        if len(cost_map) != self.max_moisture_level:
            raise ValueError("The cost map must have one entry per moisture level")

        for moisture_level in range(self.max_moisture_level):
            if moisture_level not in cost_map:
                raise ValueError(f"The cost map is missing moisture level {moisture_level}")

    def compute_step_cost(self, paid_measurement: bool) -> float:
        step_cost = 0.0

        step_cost += self.moisture_level_plant_stress_cost_map[self.moisture_level]

        if paid_measurement:
            step_cost += self.paid_measurement_fee
        return step_cost

    def reset(self, seed: int = 0) -> None:
        self._rng = np.random.default_rng(seed)
        self.moisture_level = self._rng.integers(low=0, high=self.max_moisture_level)
        self.plant_stress = 0
        self.total_cost = 0

    def step(self, paid_measurement: bool) -> None:
        if self.moisture_level < self.max_moisture_level - 1:
            self.moisture_level += self._rng.integers(2)
        self.total_cost += self.compute_step_cost(paid_measurement=paid_measurement)
