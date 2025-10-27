import numpy as np

# Define basic quantum gates
GATES = {
    'I': np.array([[1, 0], [0, 1]]),
    'X': np.array([[0, 1], [1, 0]]),
    'Y': np.array([[0, -1j], [1j, 0]]),
    'Z': np.array([[1, 0], [0, -1]]),
    'H': (1 / np.sqrt(2)) * np.array([[1, 1], [1, -1]])
}

def tensor_product(gates):
    result = gates[0]
    for g in gates[1:]:
        result = np.kron(result, g)
    return result

def apply_gate(state, gate, target_qubit, total_qubits):
    ops = []
    for i in range(total_qubits):
        ops.append(gate if i == target_qubit else GATES['I'])
    full_gate = tensor_product(ops)
    return full_gate @ state

def initialize_state(n):
    state = np.zeros((2**n,), dtype=complex)
    state[0] = 1
    return state

def measure_probabilities(state):
    return np.abs(state) ** 2

def run_custom_circuit():
    n_qubits = 2
    state = initialize_state(n_qubits)
    print("Initial state:", state)

    # Apply H on qubit 0 and CNOT(0,1)
    state = apply_gate(state, GATES['H'], 0, n_qubits)

    # CNOT gate
    CNOT = np.array([[1,0,0,0],
                     [0,1,0,0],
                     [0,0,0,1],
                     [0,0,1,0]])
    state = CNOT @ state

    print("Final state:", state)
    print("Probabilities:", measure_probabilities(state))

if __name__ == "__main__":
    run_custom_circuit()
