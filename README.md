# Quantum Noise Simulation Using Qiskit

## About the Project

This is a beginner-level quantum computing project developed using Python and Qiskit.

The project demonstrates how noise can affect quantum circuit operations and measurement results. It uses a simple two-qubit quantum circuit to compare ideal and noisy simulations.

## Problem Statement

Quantum computers are sensitive to noise and errors during quantum operations and measurements. These errors can affect the accuracy of quantum computing results.

This project explores two types of quantum errors:

- Depolarizing Error
- Readout Error

The main objective is to understand how these errors change the measurement results of a quantum circuit.

## Technologies Used

- Python
- Qiskit
- Qiskit Aer
- Matplotlib

## Quantum Circuit

The project uses two qubits and the following quantum gates:

- Hadamard Gate (H)
- CNOT Gate (CX)
- Measurement

## Noise Model

### 1. Depolarizing Error

Simulates errors during quantum gate operations.

### 2. Readout Error

Simulates incorrect results during qubit measurement.

Both errors are configured with a probability of 5%.

## Implementation

The program performs the following steps:

1. Creates a two-qubit quantum circuit.
2. Applies Hadamard and CNOT gates.
3. Runs an ideal simulation.
4. Creates a noise model.
5. Adds depolarizing and readout errors.
6. Runs a noisy simulation.
7. Compares both results using a graph.

## How to Run

Install the required libraries:

```bash
pip install -r requirements.txt
```

Run the program:

```bash
python main.py
```

## Results

The project compares ideal and noisy measurement results.

The ideal simulation should mainly produce 00 and 11 outcomes, while the noisy simulation can also produce 01 and 10 outcomes.

A graph is generated to visualize the difference.

## Limitations

- Uses a simulator instead of a real quantum computer.
- Only two types of noise are included.
- Noise probabilities are manually selected.
- Does not include all real-world quantum hardware errors.

## Learning Outcome

Through this project, I explored quantum circuits, superposition, entanglement, depolarizing errors, readout errors, and the effects of noise on quantum measurement results.
