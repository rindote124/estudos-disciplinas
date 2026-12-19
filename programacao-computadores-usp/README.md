# Computer Programming & Scientific Computing (`programacao-computadores-usp`)

Collection of **60 Python scripts** and **1 Colab/Jupyter notebook** covering progressive topics from core programming structures to numerical methods, stochastic simulations, graph algorithms, dynamical systems, and digital image segmentation at the **University of São Paulo (USP)**.

## 📁 Directory Breakdown

```text
programacao-computadores-usp/
├── README.md
├── requirements.txt
├── lista-introducao/                # 16 introductory scripts: control flow, math functions, arrays & basic I/O
├── lista-avaliacao-1/               # Vector/matrix complexity, graphs & cellular automata
│   ├── 1.py                         # Empirical Big-O log-log benchmark: O(n) vector ops vs. O(n^3) matrix powers
│   ├── 12.py                        # Undirected graph adjacency-matrix operations & coordinate plotting
│   ├── 13_opcional_jogo_da_vida.py  # Toroidal Conway's Game of Life cellular automaton (animated)
│   └── ...
├── lista-avaliacao-2/               # Monte Carlo methods, random walks & stochastic fractals
│   ├── 5_1.py                       # Monte Carlo integration of nonlinearly bounded 2D regions (N = 50,000)
│   ├── 6.py                         # 3D Monte Carlo estimation of pi (N = 10^2 to 10^6) & relative error analysis
│   ├── 8.py                         # Self-avoiding random walk pathfinding on adjacency-list graphs
│   ├── 9.py                         # 2D lattice random walks across 10^3 to 10^6 steps
│   ├── 10.py                        # Diffusion-Limited Aggregation (DLA) fractal growth (5,000 particles, 400x400 grid)
│   └── ...
└── lista-avaliacao-3/               # Numerical PDE/ODE solvers, BFS animation & image processing
    ├── mini_projeto.py              # Jacobi & Gauss-Seidel iterative solver for mechanical & buoyancy equilibrium
    ├── algoritmo_de_flooding.py     # Real-time animated BFS wavefront propagation through random obstacles
    ├── graficacao_e_animacao.py     # 3D surface plotting (Axes3D) and dynamic visualization
    ├── codigos_colab_listas_3_e_4.ipynb
    ├── cap-3/                       # Numerical analysis & iterative schemes (7 scripts)
    ├── cap-4/                       # Image thresholding & aggregate area-fraction segmentation with OpenCV
    └── sistema-dinamico-grav/       # Two-body gravitational orbital mechanics via Velocity Verlet integration
```

## ⚙️ Running Locally

```bash
cd programacao-computadores-usp
python -m venv .venv
# Windows (PowerShell):
.\.venv\Scripts\Activate.ps1
# Linux / macOS:
# source .venv/bin/activate
pip install -r requirements.txt

# Examples:
python lista-avaliacao-3/mini_projeto.py
python lista-avaliacao-3/algoritmo_de_flooding.py
python lista-avaliacao-2/10.py
```
