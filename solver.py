import numpy as np
from .material import Material
from .boundary import BoundaryCondition


class HeatSolver1D:
    """Résolution numérique de l'équation de la chaleur 1D en régime transitoire (FDM explicite)."""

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
            raise ValueError("nx doit être supérieur ou égal à 3.")
        self.material = material
        self.length = float(length)
        self.nx = int(nx)
        self.dx = self.length / (self.nx - 1)
        self.x = np.linspace(0.0, self.length, self.nx)

        self.bc_left = bc_left
        self.bc_right = bc_right

        self.T = np.full(self.nx, float(t_init), dtype=float)
        self.bc_left.apply(self.T, self.dx, "left")
        self.bc_right.apply(self.T, self.dx, "right")

    def stability_number(self, dt: float) -> float:
        """Nombre de Fourier numérique r = alpha * dt / dx^2."""
        return self.material.alpha * dt / (self.dx ** 2)

    def step(self, dt: float) -> None:
        """Avance la solution d'un pas de temps dt."""
        r = self.stability_number(dt)
        if r > 0.5:
            raise ValueError(
                f"Schéma instable : r = {r:.3f} > 0.5. Réduisez dt ou augmentez dx."
            )

        T_new = self.T.copy()
        T_new[1:-1] = self.T[1:-1] + r * (
            self.T[2:] - 2.0 * self.T[1:-1] + self.T[:-2]
        )
        self.bc_left.apply(T_new, self.dx, "left")
        self.bc_right.apply(T_new, self.dx, "right")
        self.T = T_new

    def solve(self, total_time: float, dt: float, save_every: int = 1) -> tuple[np.ndarray, np.ndarray]:
        """Simule l'évolution thermique jusqu'à total_time."""
        steps = int(total_time / dt)
        times = [0.0]
        history = [self.T.copy()]

        for n in range(1, steps + 1):
            self.step(dt)
            if n % save_every == 0 or n == steps:
                times.append(n * dt)
                history.append(self.T.copy())

        return np.array(times), np.array(history)
