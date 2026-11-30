
# Step 1: Import libraries
from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator
from qiskit_aer.noise import NoiseModel, depolarizing_error, ReadoutError
import matplotlib.pyplot as plt


# Step 2: Create a quantum circuit
circuit = QuantumCircuit(2, 2)

circuit.h(0)
circuit.cx(0, 1)

circuit.measure([0, 1], [0, 1])

print("Quantum Circuit:")
print(circuit.draw())


# Step 3: Run the ideal simulation
ideal_simulator = AerSimulator()

compiled_circuit = transpile(circuit, ideal_simulator)

ideal_result = ideal_simulator.run(
    compiled_circuit,
    shots=1000,
    seed_simulator=42
).result()

ideal_counts = ideal_result.get_counts()

print("\nIdeal Simulation Results:")
print(ideal_counts)


# Step 4: Create a noise model
noise_model = NoiseModel()

error_1 = depolarizing_error(0.05, 1)

error_2 = depolarizing_error(0.05, 2)

noise_model.add_all_qubit_quantum_error(error_1, ["h"])
noise_model.add_all_qubit_quantum_error(error_2, ["cx"])


# Step 5: Create readout error
readout_error = ReadoutError([
    [0.95, 0.05],
    [0.05, 0.95]
])

noise_model.add_all_qubit_readout_error(readout_error)


# Step 6: Run the noisy simulation
noisy_simulator = AerSimulator(noise_model=noise_model)

compiled_noisy_circuit = transpile(circuit, noisy_simulator)

noisy_result = noisy_simulator.run(
    compiled_noisy_circuit,
    shots=1000,
    seed_simulator=42
).result()

noisy_counts = noisy_result.get_counts()

print("\nNoisy Simulation Results:")
print(noisy_counts)


# Step 7: Compare the results using a graph

outcomes = ["00", "01", "10", "11"]

ideal_values = [
    ideal_counts.get(x, 0) / 1000
    for x in outcomes
]

noisy_values = [
    noisy_counts.get(x, 0) / 1000
    for x in outcomes
]

positions = range(len(outcomes))
width = 0.35

plt.bar(
    [x - width/2 for x in positions],
    ideal_values,
    width,
    label="Ideal Simulation"
)

plt.bar(
    [x + width/2 for x in positions],
    noisy_values,
    width,
    label="Noisy Simulation"
)

plt.xlabel("Measurement Outcomes")
plt.ylabel("Probability")
plt.title("Ideal vs Noisy Quantum Simulation")

plt.xticks(list(positions), outcomes)
plt.legend()
plt.grid(axis="y", alpha=0.3)

plt.tight_layout()
plt.show()


# Step 8: Finish
print("\nQuantum Noise Simulation Completed!")

