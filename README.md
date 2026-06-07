# MD-PubChem
🧬 Molecular Dynamics as a Dynamical System in Hilbert Space + Energy Functional

## 📌 Project Overview

This project explores **Molecular Dynamics (MD)** from a functional analysis perspective by modeling molecular systems as trajectories in a finite-dimensional **Hilbert space**. The system evolution is governed by an energy functional, allowing interpretation of molecular motion as a dynamical system.

Real molecular structures are used as input data (from chemical databases), and their time evolution is simulated using classical physics-based molecular dynamics.

The project combines:
- computational physics
- numerical simulation
- functional analysis concepts
- data-driven molecular modeling

---

## 🧠 Mathematical Framework

The molecular system is represented as:

\[
x(t) \in \mathbb{R}^{3N}
\]

where \(N\) is the number of atoms.

### Key concepts:

- **Hilbert space representation**:  
  The system state is a vector in \( \mathbb{R}^{3N} \) equipped with the Euclidean inner product.

- **Energy functional**:
\[
E(x) = \sum_{i<j} V(r_{ij})
\]
where \(V\) is a pairwise potential (e.g., Lennard-Jones).

- **Dynamical system**:
\[
x_{t+1} = T(x_t)
\]
induced by numerical integration of Newton’s equations.

- **Norm interpretation**:
\[
\|x(t)\| \quad \text{as system magnitude in Hilbert space}
\]

---

## 🧪 Data Source

The molecular structures are obtained from the **PubChem** database, which provides:
- 3D molecular conformations
- atomic coordinates
- chemical structure graphs

Alternatively, small protein structures from the **Protein Data Bank (PDB)** can also be used.

---

## ⚙️ Methodology

1. Load molecular structure (PubChem / PDB)
2. Extract atomic coordinates
3. Initialize velocities randomly
4. Compute interatomic forces (Lennard-Jones potential)
5. Integrate equations of motion (Velocity Verlet scheme)
6. Track:
   - total energy
   - Hilbert space norm
   - system trajectory

---

## 📊 Outputs

The simulation produces:

- 🧬 Animated molecular motion (2D projection)
- 📈 Energy functional evolution over time
- 📉 Norm evolution in Hilbert space
- 🎥 MP4 visualization of dynamics

---

## 🛠️ Technologies Used

- Python
- NumPy
- Matplotlib
- RDKit (for molecular structures)
- Biopython (optional for PDB parsing)

---

## 🎥 Example Results

- Stable molecular trajectories under Lennard-Jones dynamics
- Energy oscillations around equilibrium states
- Visualization of molecular systems as dynamical systems in Euclidean/Hilbert space

---

## 🚀 Key Idea

Instead of viewing molecules purely as physical objects, this project interprets them as:

> trajectories in a Hilbert space governed by an energy functional.

This allows the application of tools from:
- functional analysis
- operator theory
- dynamical systems

to molecular modeling.

---

## 📁 Possible Extensions

- Koopman operator analysis of molecular dynamics
- Spectral decomposition of molecular motion
- 3D visualization with real-time rendering
- Comparison between PubChem molecules and protein structures

---

## 📌 Author Notes

This project is part of an exploration of how **mathematical analysis (especially functional analysis)** can be applied to computational molecular physics.
