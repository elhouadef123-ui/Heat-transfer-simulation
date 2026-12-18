# Transfert de Chaleur 1D en Régime Transitoire (POO2 - Python)

Projet réalisé dans le cadre du module **POO2** — **L3 Physique Énergétique (USTHB)** par **Chafia Elhouadef**.

## 1. Problème physique
Simulation de la conduction thermique unidimensionnelle (1D) en régime transitoire dans une barre solide de longueur $L$ :

$$\frac{\partial T}{\partial t} = \alpha \frac{\partial^2 T}{\partial x^2}, \qquad \alpha = \frac{k}{\rho c_p}$$

- **Condition initiale :** $T(x, 0) = 20\,^\circ\text{C}$
- **Bord gauche ($x=0$) :** Température imposée $T(0, t) = 100\,^\circ\text{C}$ (Dirichlet)
- **Bord droit ($x=L$) :** Paroi isolée thermiquement $\frac{\partial T}{\partial x}(L, t) = 0$ (Neumann)
- **Méthode numérique :** Différences finies explicite (FDM), avec vérification du critère de stabilité $r = \frac{\alpha \Delta t}{\Delta x^2} \le 0.5$.

## 2. Architecture Orientée Objet (POO)
```text
heat-transfer-oop-l3/
├── src/
│   ├── __init__.py
│   ├── material.py        # Classe Material (k, rho, cp, diffusivité alpha)
│   ├── boundary.py        # Classe abstraite BoundaryCondition, DirichletBC, NeumannBC
│   └── solver.py          # Classe HeatSolver1D (discrétisation et résolution)
├── tests/
│   └── test_solver.py     # Tests unitaires (stabilité, diffusivité)
├── results/
│   └── temperature_profile.png
├── main.py                # Point d'entrée de la simulation
├── requirements.txt
└── README.md
```

## 3. Exécution
```bash
pip install -r requirements.txt
python main.py
pytest
```

## 4. Résultat
![Profil de température](results/temperature_profile.png)
