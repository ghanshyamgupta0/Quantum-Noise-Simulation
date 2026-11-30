
from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator
from qiskit_aer.noise import NoiseModel, depolarizing_error, ReadoutError
import matplotlib.pyplot as plt

shots = 1000

#create a bellstate circuit
circuit = QuantumCircuit(2, 2)
circuit.h(0)
circuit.cx(0, 1)
circuit.measure([0, 1], [0, 1])

print(circuit.draw())

#ideal simulation
ideal_simulator = AerSimulator()
compiled_circuit = transpile(circuit, ideal_simulator)

ideal_result = ideal_simulator.run(
    compiled_circuit, shots=shots
).result()

ideal_counts = ideal_result.get_counts()
print("Ideal results:", ideal_counts)

#create the noise model
noise_model = NoiseModel()

error_1 = depolarizing_error(0.05, 1)
error_2 = depolarizing_error(0.05, 2)

noise_model.add_all_qubit_quantum_error(error_1, ["h"])
noise_model.add_all_qubit_quantum_error(error_2, ["cx"])

readout_error = ReadoutError([
    [0.95, 0.05],
    [0.05, 0.95]
])

noise_model.add_all_qubit_readout_error(readout_error)

#Noisy simulatio
noisy_simulator = AerSimulator(noise_model=noise_model)
compiled_noisy = transpile(circuit, noisy_simulator)

noisy_result = noisy_simulator.run(
    compiled_noisy, shots=shots
).result()

noisy_counts = noisy_result.get_counts()
print("Noisy results:", noisy_counts)

#compare ideal and noisy resulta
outcomes = ["00", "01", "10", "11"]

ideal_values = [ideal_counts.get(x, 0) / shots for x in outcomes]
noisy_values = [noisy_counts.get(x, 0) / shots for x in outcomes]

positions = range(len(outcomes))
width = 0.35

plt.bar([x - width/2 for x in positions], ideal_values,
        width, label="Ideal")

plt.bar([x + width/2 for x in positions], noisy_values,
        width, label="Noisy")

plt.xlabel("Measurement Outcomes")
plt.ylabel("Probability")
plt.title("Ideal vs Noisy Results")
plt.xticks(list(positions), outcomes)
plt.legend()
plt.show()
