import pytest
from src.material import Material
from src.boundary import DirichletBC, NeumannBC
from src.solver import HeatSolver1D


def test_unstable_dt_raises():
    steel = Material("Steel", k=50.0, rho=7850.0, cp=490.0)
    solver = HeatSolver1D(
        steel,
        length=0.2,
        nx=51,
        t_init=20.0,
        bc_left=DirichletBC(100.0),
        bc_right=NeumannBC(0.0),
    )
    with pytest.raises(ValueError):
        solver.solve(total_time=1.0, dt=10.0)


def test_material_alpha():
    copper = Material("Copper", k=401.0, rho=8960.0, cp=385.0)
    assert copper.alpha > 0
