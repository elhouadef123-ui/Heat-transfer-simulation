import pytest

from src.boundary import BoundaryCondition
from src.material import Material
from src.solver import HeatSolver


def test_material_diffusivity():
    mat = Material(name="Steel", density=7850.0, specific_heat=490.0, conductivity=50.0)
    expected = 50.0 / (7850.0 * 490.0)
    assert pytest.approx(mat.diffusivity()) == expected


def test_boundary_dirichlet():
    bc = BoundaryCondition(kind="dirichlet", value=373.15)
    assert bc.apply(T=[300.0, 310.0, 320.0], dx=0.01, dt=0.1, is_left=True) == 373.15


def test_solver_initialization():
    mat = Material(name="Aluminum", density=2700.0, specific_heat=900.0, conductivity=205.0)
    left_bc = BoundaryCondition(kind="dirichlet", value=400.0)
    right_bc = BoundaryCondition(kind="dirichlet", value=300.0)
    solver = HeatSolver(length=1.0, nx=10, material=mat, left_bc=left_bc, right_bc=right_bc)
    assert solver is not None
