from pathlib import Path
import matplotlib.pyplot as plt
from src.material import Material
from src.boundary import DirichletBC, NeumannBC
from src.solver import HeatSolver1D


def main():
    results_dir = Path("results")
    results_dir.mkdir(exist_ok=True)

    # Propriétés du cuivre
    copper = Material(name="Copper", k=401.0, rho=8960.0, cp=385.0)

    # Gauche : 100 °C imposée (Dirichlet) | Droite : isolée (Neumann, flux = 0)
    solver = HeatSolver1D(
        material=copper,
        length=0.5,
        nx=51,
        t_init=20.0,
        bc_left=DirichletBC(100.0),
        bc_right=NeumannBC(0.0),
    )

    dt = 0.05
    total_time = 30.0
    times, history = solver.solve(total_time=total_time, dt=dt, save_every=20)

    plt.figure(figsize=(8, 5))
    indices = [0, len(times) // 4, len(times) // 2, 3 * len(times) // 4, -1]
    for idx in indices:
        plt.plot(solver.x, history[idx], label=f"t = {times[idx]:.1f} s")

    plt.xlabel("Position x (m)")
    plt.ylabel("Température T (°C)")
    plt.title(f"Conduction thermique 1D transitoire ({copper.name})")
    plt.legend()
    plt.grid(True, linestyle="--", alpha=0.6)
    plt.tight_layout()

    out_path = results_dir / "temperature_profile.png"
    plt.savefig(out_path, dpi=200)
    print(f"Graphique enregistré dans : {out_path}")


if __name__ == "__main__":
    main()
