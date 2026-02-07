# ⚛️ QAOA-Fortran-Hybrid
**Bridging High-Performance Fortran with Variational Quantum Algorithms**

## 🚀 Overview
This project demonstrates a hybrid quantum-classical optimization workflow. It uses the **Quantum Approximate Optimization Algorithm (QAOA)** to find the ground state of a quadratic Hamiltonian, while offloading the objective function evaluation to a compiled **Fortran 90** shared library.

By combining **Qiskit 1.0+** with legacy numerical computing, this repository shows how industrial-grade Fortran kernels can be integrated into modern quantum stacks without rewriting core logic.

## 🛠️ Tech Stack
- **Quantum Framework:** [Qiskit](https://www.ibm.com) (using the Sampler Primitive)
- **Simulator:** [Qiskit Aer](https://github.com)
- **Classical Kernel:** Fortran 90 (compiled as a `.so` library)
- **Interoperability:** Python `ctypes` & `ISO_C_BINDING`
- **Optimizer:** [SciPy COBYLA](https://docs.scipy.org)

## 🧬 Mathematical Background
The goal is to minimize a quadratic function:
$$f(x_1, x_2, x_3) = x_1x_2 + x_2x_3 + x_1x_3$$
where $x \in \{0, 1\}$.

1. **The Quantum Ansatz:** We prepare a trial state $|\psi(\gamma, \beta)\rangle$ using $p$ layers of cost and mixer Hamiltonians.
2. **The Hybrid Loop:** The quantum computer samples bitstrings, and the **Fortran logic** calculates the specific cost for each state to guide the classical optimizer.
3. **The Result:** The algorithm converges on the bitstring that minimizes the energy defined in the Fortran source.

## 🏗️ Getting Started

### 1. Compile the Fortran Kernel
```bash
gfortran -shared -fPIC -o fortran_obj.so your_fortran_file.f90
### Run optimization
python qaoa_fortran_hybrid.py
