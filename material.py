from dataclasses import dataclass


@dataclass
class Material:
    """Représente un matériau solide et ses propriétés thermophysiques."""
    name: str
    k: float    # Conductivité thermique [W/(m·K)]
    rho: float  # Masse volumique [kg/m³]
    cp: float   # Chaleur spécifique massique [J/(kg·K)]

    @property
    def alpha(self) -> float:
        """Diffusivité thermique [m²/s]."""
        if self.rho <= 0 or self.cp <= 0:
            raise ValueError("rho et cp doivent être strictement positifs.")
        return self.k / (self.rho * self.cp)
