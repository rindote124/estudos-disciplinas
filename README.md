# University Coursework (`estudos-disciplinas`)

> **Status:** 🟢 Active Repository — University of São Paulo (**USP**)

Monorepo organizing source code, numerical simulations, and algorithmic assignments developed across undergraduate Computer Science and Scientific Computing courses at **USP**.

## 📚 Courses Index

| Directory | Course | Main Topics | Stack |
| :--- | :--- | :--- | :--- |
| [`programacao-computadores-usp/`](./programacao-computadores-usp/) | **Computer Programming & Scientific Computing (USP)** | Python fundamentals to scientific computing: empirical Big-O complexity ($O(n)$ vs. $O(n^3)$), graph representations & random walks, cellular automata (Game of Life), Monte Carlo integration, Diffusion-Limited Aggregation (DLA), BFS wavefront animation, Velocity Verlet two-body orbital dynamics, iterative linear solvers (Jacobi & Gauss-Seidel), and image thresholding/segmentation. | Python, NumPy, Pandas, Matplotlib, OpenCV |

## 🚀 Highlighted Implementations

- **[Iterative Mechanical & Buoyancy Equilibrium Solver](./programacao-computadores-usp/lista-avaliacao-3/mini_projeto.py)** — Finite-difference static equilibrium solver comparing **Jacobi** and **Gauss-Seidel** iterative relaxation (`tol = 1e-6`) across discretized meshes (`N = 10..80`) under gravity, point loads, and buoyancy forces.
- **[Diffusion-Limited Aggregation (DLA) Fractal Simulator](./programacao-computadores-usp/lista-avaliacao-2/10.py)** — 2D Brownian particle simulation (`5,000` particles on a `400×400` grid) modeling stochastic cluster growth.
- **[3D & Bounded-Region Monte Carlo Integration](./programacao-computadores-usp/lista-avaliacao-2/)** — Numerical estimation of $\pi$ in 3D up to $10^6$ samples ([`6.py`](./programacao-computadores-usp/lista-avaliacao-2/6.py)) and nonlinear bounded-area integration ([`5_1.py`](./programacao-computadores-usp/lista-avaliacao-2/5_1.py)).
- **[Animated BFS Obstacle Wavefront](./programacao-computadores-usp/lista-avaliacao-3/algoritmo_de_flooding.py)** — Layer-by-layer Breadth-First Search (`collections.deque`) flood-fill over grids with `40%` random obstacle density, animated with `FuncAnimation`.
- **[Velocity Verlet Two-Body Gravitational Dynamics](./programacao-computadores-usp/lista-avaliacao-3/sistema-dinamico-grav/)** — Symplectic Velocity Verlet orbital integrator tracking trajectories and kinetic/mechanical energy across mass ratios.
