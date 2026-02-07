import ctypes
import numpy as np
from qiskit.quantum_info import SparsePauliOp
from qiskit.circuit.library import QAOAAnsatz
from qiskit_aer.primitives import Sampler
from qiskit_algorithms.optimizers import COBYLA

# 1. Fortran Integration (Shared Library)
# Ensure you compiled with: gfortran -shared -fPIC -o fortran_obj.so your_code.f90
lib = ctypes.CDLL('./fortran_obj.so')
eval_obj = lib.eval_obj
eval_obj.argtypes = [
    np.ctypeslib.ndpointer(dtype=np.float32, flags="C_CONTIGUOUS"),
    ctypes.c_int,
    ctypes.POINTER(ctypes.c_float)
]
eval_obj.restype = None

def fortran_objective(x):
    """Bridge function to call Fortran logic from Python."""
    arr = np.array(x, dtype=np.float32)
    val = ctypes.c_float(0)
    eval_obj(arr, len(arr), ctypes.byref(val))
    return val.value

# 2. Setup QAOA Structure
# Problem: x1*x2 + x2*x3 + x1*x3 
# Expressed as an Ising Hamiltonian (Pauli Z operators)
hamiltonian = SparsePauliOp.from_list([("ZZI", 1.0), ("IZZ", 1.0), ("ZIZ", 1.0)])

# Create the parameterized QAOA circuit
ansatz = QAOAAnsatz(cost_operator=hamiltonian, reps=2)

# IMPORTANT: Add measurements to satisfy the Sampler primitive requirement
ansatz.measure_all()

# Use the high-performance Aer Sampler
sampler = Sampler()

# 3. Hybrid Optimization Loop

def objective_function(params):
    """
    Classical objective function for COBYLA.
    Executes the quantum circuit and evaluates results with Fortran.
    """
    # 1. Run the quantum circuit with current parameters
    job = sampler.run(ansatz, params)
    result = job.result()
    
    # 2. Get the quasi-probability distribution (bitstrings and their weights)
    # quasi_dists[0] contains {bitstring_int: probability}
    probs = result.quasi_dists[0]
    
    expected_value = 0
    num_qubits = ansatz.num_qubits
    
    for bit_int, prob in probs.items():
        # Convert integer key to bitstring list (e.g., 5 -> [1, 0, 1])
        bitstring = [int(b) for b in format(bit_int, f'0{num_qubits}b')]
        
        # 3. Calculate "cost" using the Fortran project
        cost = fortran_objective(bitstring)
        
        # Accumulate the weighted average (Expectation Value)
        expected_value += prob * cost
        
    return expected_value

# 4. Execute Optimization
optimizer = COBYLA(maxiter=50)
initial_point = np.random.rand(ansatz.num_parameters)

print("Starting Hybrid Quantum-Fortran Optimization...")
opt_result = optimizer.minimize(fun=objective_function, x0=initial_point)

print("\n--- Optimization Complete ---")
print(f"Optimal Parameters: {opt_result.x}")
print(f"Minimum Value found by Fortran: {opt_result.fun}")
