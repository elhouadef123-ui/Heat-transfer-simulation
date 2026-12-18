from abc import ABC, abstractmethod
import numpy as np


class BoundaryCondition(ABC):
    """Interface abstraite pour les conditions aux limites."""

    @abstractmethod
    def apply(self, T: np.ndarray, dx: float, side: str) -> None:
        pass


class DirichletBC(BoundaryCondition):
    """Condition de Dirichlet (température imposée) : T = value."""

    def __init__(self, value: float):
        self.value = float(value)

    def apply(self, T: np.ndarray, dx: float, side: str) -> None:
        if side == "left":
            T[0] = self.value
        elif side == "right":
            T[-1] = self.value
        else:
            raise ValueError("side doit être 'left' ou 'right'.")


class NeumannBC(BoundaryCondition):
    """Condition de Neumann (flux imposé ; 0 = paroi isolée thermiquement)."""

    def __init__(self, flux: float = 0.0):
        self.flux = float(flux)

    def apply(self, T: np.ndarray, dx: float, side: str) -> None:
        if side == "left":
            T[0] = T[1] - self.flux * dx
        elif side == "right":
            T[-1] = T[-2] + self.flux * dx
        else:
            raise ValueError("side doit être 'left' ou 'right'.")
