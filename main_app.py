import streamlit as st
import matplotlib.pyplot as plt
import numpy as np
from qiskit import QuantumCircuit
from qiskit_aer import Aer
from qiskit.visualization import plot_histogram, plot_bloch_multivector
from qiskit.quantum_info import Statevector

st.set_page_config(page_title="🧠 Quantum Sandbox", layout="wide")
st.title("🧠 Quantum Sandbox – Play with Qubits!")

# --- Sidebar: Qubit setup ---
num_qubits = st.sidebar.slider("Number of Qubits", 1, 3, 2)
qc = QuantumCircuit(num_qubits)

st.sidebar.markdown("### Apply Gates")
if st.sidebar.button("Hadamard on Q0"): qc.h(0)
if st.sidebar.button("X on Q0"): qc.x(0)
if num_qubits >= 2 and st.sidebar.button("CNOT 0→1"): qc.cx(0, 1)
if num_qubits >= 2 and st.sidebar.button("X on Q1"): qc.x(1)
if st.sidebar.button("Reset Circuit"): qc = QuantumCircuit(num_qubits)

# --- Display Circuit Diagram ---
st.subheader("Quantum Circuit Diagram")
st.text(qc.draw())

# --- Visualize Qubits as Circles ---
st.subheader("Qubit States (Circles)")
backend = Aer.get_backend("aer_simulator")
statevec = Statevector.from_instruction(qc)
probs = np.abs(statevec.data) ** 2

fig, ax = plt.subplots(figsize=(num_qubits*2, 2))
ax.axis("off")

for i in range(num_qubits):
    # Determine qubit color based on probabilities
    if num_qubits == 1:
        p0 = probs[0]
        p1 = probs[1]
    elif num_qubits == 2:
        # marginal probability for each qubit
        p0 = probs[0] + probs[1]  # qubit 0 is 0
        p1 = probs[0] + probs[2]  # qubit 1 is 0
    elif num_qubits == 3:
        # For simplicity take sum of states where qubit is 0
        p0 = sum(probs[j] for j in range(8) if j & 0b100 == 0)
        p1 = sum(probs[j] for j in range(8) if j & 0b010 == 0)
    else:
        p0 = p1 = 1

    color = (1-p0, 1-p1, 0.5)  # RGB
    circle = plt.Circle((i*2+1, 1), 0.6, color=color)
    ax.add_patch(circle)
    ax.text(i*2+1, 1, f"Q{i}", ha="center", va="center", color="white", fontsize=12)

st.pyplot(fig)

# --- Bell State Challenge ---
st.subheader("🎯 Bell State Challenge")
st.markdown("""
Goal: Create an entangled state so that measuring Q0 and Q1 always gives the same value.
Try using H and CNOT gates on 2 qubits.
""")
if num_qubits >= 2:
    qc_test = qc.copy()
    qc_test.measure_all()
    job = backend.run(qc_test, shots=1024)
    result = job.result()
    counts = result.get_counts()
    st.markdown("**Simulation Result:**")
    st.pyplot(plot_histogram(counts))
    # Check if Bell state succeeded
    if '00' in counts and '11' in counts and len(counts) == 2:
        st.success("✅ Perfect! You've created a Bell state!")
    elif len(counts) > 0:
        st.info("ℹ️ Keep trying to make a Bell state.")

# --- Bloch Sphere for First Qubit ---
st.subheader("Bloch Sphere (Q0)")
fig2 = plot_bloch_multivector(statevec)
st.pyplot(fig2)
