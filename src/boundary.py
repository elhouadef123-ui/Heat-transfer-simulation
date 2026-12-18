from dataclasses import dataclass
import numpy as np


@dataclass
class BoundaryCondition:
    kind: str  # "dirichlet", "neumann", "robin"
    value: float
    h: float = 0.0
    t_inf: float = 0.0

    def apply(self, T: np.ndarray, dx: float, dt: float, is_left: bool) -> float:
        if self.kind == "dirichlet":
            return float(self.value)
        if self.kind == "neumann":
            return float(T[1] + self.value * dx) if is_left else float(T[-2] + self.value * dx)
        raise ValueError(f"Unsupported boundary condition: {self.kind}")
