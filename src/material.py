from dataclasses import dataclass


@dataclass
class Material:
    name: str
    density: float        # kg/m^3
    specific_heat: float  # J/(kg*K)
    conductivity: float   # W/(m*K)

    def diffusivity(self) -> float:
        return self.conductivity / (self.density * self.specific_heat)
