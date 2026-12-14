"""
Quantum Random Number Generator (QRNG) & Fair 6-Sided Quantum Dice Simulator
Built with IBM Qiskit & Qiskit AerSimulator
Author: Faizan Firoz Shah
"""

import random
import numpy as np
import matplotlib.pyplot as plt
from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator


def run_quantum_coin_flip(simulator: AerSimulator, shots: int = 1024):
    """Creates a 1-qubit Hadamard superposition circuit and runs measurement shots."""
    coin_qc = QuantumCircuit(1, 1)
    coin_qc.h(0)              # Prepare |+> = (|0> + |1>) / sqrt(2)
    coin_qc.measure(0, 0)     # Collapse superposition into classical 0 or 1

    result = simulator.run(coin_qc, shots=shots).result()
    counts = result.get_counts()
    return coin_qc, counts


def run_classical_coin_flip(shots: int = 1024):
    """Generates a classical PRNG baseline using Python's random module."""
    flips = [str(random.randint(0, 1)) for _ in range(shots)]
    return {"0": flips.count("0"), "1": flips.count("1")}


def roll_quantum_dice(simulator: AerSimulator):
    """Uses 3 qubits in superposition (8 states: 0-7) with rejection sampling for faces 1-6."""
    dice_qc = QuantumCircuit(3, 3)
    dice_qc.h([0, 1, 2])
    dice_qc.measure([0, 1, 2], [0, 1, 2])

    while True:
        counts = simulator.run(dice_qc, shots=1).result().get_counts()
        bitstring = list(counts.keys())[0]
        value = int(bitstring, 2)
        if value < 6:
            return value + 1, dice_qc


def main():
    simulator = AerSimulator()
    shots = 1024

    # Part 1: 1-Qubit Quantum Coin Flip vs. Classical PRNG
    coin_qc, quantum_counts = run_quantum_coin_flip(simulator, shots=shots)
    classical_counts = run_classical_coin_flip(shots=shots)

    print("=== 1-Qubit Quantum Coin Flip Circuit ===")
    print(coin_qc.draw(output="text"))
    print(f"Quantum Coin Counts ({shots} shots): {quantum_counts}")
    print(f"Classical PRNG Counts ({shots} shots): {classical_counts}")

    # Part 2: 3-Qubit Quantum 6-Sided Dice (600 rolls)
    dice_rolls = []
    sample_dice_qc = None
    for _ in range(600):
        roll, sample_dice_qc = roll_quantum_dice(simulator)
        dice_rolls.append(roll)

    print("\n=== 3-Qubit Quantum Dice Circuit ===")
    print(sample_dice_qc.draw(output="text"))

    # Part 3: Plot Comparative Histograms
    fig, axes = plt.subplots(1, 2, figsize=(12, 4.5))

    labels = ["0 (Heads)", "1 (Tails)"]
    q_vals = [quantum_counts.get("0", 0), quantum_counts.get("1", 0)]
    c_vals = [classical_counts.get("0", 0), classical_counts.get("1", 0)]
    x = np.arange(len(labels))
    width = 0.35

    axes[0].bar(x - width / 2, q_vals, width, label="Quantum (H-Gate)", color="#0f62fe")
    axes[0].bar(x + width / 2, c_vals, width, label="Classical (PRNG)", color="#6f6f6f")
    axes[0].axhline(shots / 2, color="red", linestyle="--", linewidth=1, label="Ideal 50% (512)")
    axes[0].set_title("Quantum vs. Classical Coin Flip (1,024 Shots)")
    axes[0].set_xticks(x)
    axes[0].set_xticklabels(labels)
    axes[0].set_ylabel("Counts")
    axes[0].legend()

    faces = [1, 2, 3, 4, 5, 6]
    face_counts = [dice_rolls.count(f) for f in faces]
    axes[1].bar(faces, face_counts, color="#6929c4")
    axes[1].axhline(100, color="red", linestyle="--", linewidth=1, label="Ideal Uniform (100)")
    axes[1].set_title("3-Qubit Quantum Dice Distribution (600 Rolls)")
    axes[1].set_xlabel("Dice Face")
    axes[1].set_ylabel("Frequency")
    axes[1].set_xticks(faces)
    axes[1].legend()

    plt.tight_layout()
    plt.savefig("quantum_rng_results.png", dpi=150)
    plt.show()


if __name__ == "__main__":
    main()
