import numpy as np
from .material import Material
from .boundary import BoundaryCondition


class HeatSolver1D:
    """Résolution numérique de l'équation de la chaleur 1D en régime transitoire."""

    def __init__(
        self,
        material: Material,
        length: float,
        nx: int,
        t_init: float,
        bc_left: BoundaryCondition,
        bc_right: BoundaryCondition,
    ):
        if nx < 3:
            raise ValueError("nx doit être >= 3")
        self.material = material
        self.length = length
        self.nx = nx
        self.t_init = t_init
        self.bc_left = bc_left
        self.bc_right = bc_right
        self.dx = length / (nx - 1)
        self.x = np.linspace(0.0, length, nx)
        self.T = np.full(nx, t_init, dtype=float)

    def step(self, dt: float) -> np.ndarray:
        alpha = self.material.diffusivity()
        r = alpha * dt / (self.dx ** 2)
        T_new = self.T.copy()

        T_new[1:-1] = self.T[1:-1] + r * (self.T[2:] - 2.0 * self.T[1:-1] + self.T[:-2])
        T_new[0] = self.bc_left.apply(T_new, self.dx, dt, is_left=True)
        T_new[-1] = self.bc_right.apply(T_new, self.dx, dt, is_left=False)

        self.T = T_new
        return self.T
