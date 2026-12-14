# Quantum Random Number Generator (QRNG) & Fair Quantum Dice Simulator

[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![Qiskit](https://img.shields.io/badge/IBM%20Qiskit-AerSimulator-6929C4?logo=ibm&logoColor=white)](https://www.ibm.com/quantum/qiskit)
[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/drive/1griizuKPe94779H66iFzvb8mRr0JOTYx?usp=sharing)

An end-to-end quantum randomness and unbiased sampling project built using **IBM Qiskit** and **Qiskit Aer (`AerSimulator`)** as part of the **IBM & 1M1B / Edunet Foundation Quantum Computing Virtual Internship**.

---

## Overview

Classical computers rely on deterministic Pseudo-Random Number Generators (PRNGs) initialized with a seed—meaning outputs can be predicted if the internal state is compromised. This project demonstrates how quantum superposition and measurement collapse generate inherently probabilistic bits, and scales the approach from a single-qubit coin flip to an unbiased 3-qubit 6-sided quantum dice.

### Key Features
- **1-Qubit Quantum Coin Flip:** Uses a Hadamard ($H$) gate to place $\vert{}0\rangle$ into an equal superposition $\vert{}+\rangle = \frac{1}{\sqrt{2}}(\vert{}0\rangle + \vert{}1\rangle)$ and measures collapse across 1,024 shots.
- **Classical PRNG Benchmark:** Compares quantum measurement distributions side by side against Python's classical `random` module.
- **3-Qubit Fair Quantum Dice:** Applies parallel Hadamard gates ($H^{\otimes 3}$) across 3 qubits ($2^3 = 8$ states: `000`–`111`) and uses **rejection sampling** (discarding states `6` and `7`) to avoid modulo bias across 600 simulated rolls.

---

## Repository Structure

```text
Quantum-RNG-Dice-Qiskit/
├── assets/
│   └── quantum_rng_chart.png                         # Dual comparison bar chart from Colab
├── notebooks/
│   └── Quantum_Random_Number_Generator_Project.ipynb # Executed Google Colab notebook with outputs
├── presentation/
│   └── Faizan_Shah_IBM_Quantum_Internship_Project.pptx # 12-slide project presentation
├── src/
│   └── qrng_simulator.py                             # Standalone Python script version
├── requirements.txt                                  # Exact package dependencies
└── README.md                                         # Project documentation
```

---

## Quantum Circuits

### 1. Single-Qubit Coin Flip Circuit
```text
     ┌───┐┌─┐
  q: ┤ H ├┤M├
     └───┘└╥┘
c: 1/══════╩═
           0
```

### 2. Three-Qubit Quantum Dice Circuit
```text
     ┌───┐┌─┐
q_0: ┤ H ├┤M├──────
     ├───┤└╥┘┌─┐
q_1: ┤ H ├─╫─┤M├───
     ├───┤ ║ └╥┘┌─┐
q_2: ┤ H ├─╫──╫─┤M├
     └───┘ ║  ║ └╥┘
c: 3/══════╩══╩══╩═
           0  1  2
```

---

## Simulation Results

![Quantum RNG and Dice Results](assets/quantum_rng_chart.png)

| Experiment | Configuration | Outcome Summary | Key Takeaway |
| :--- | :--- | :--- | :--- |
| **1-Qubit Quantum Coin** | 1,024 shots on `AerSimulator` | ~50% `0` (Heads) / ~50% `1` (Tails) | Converges to Born's Rule statistically while staying unpredictable per shot |
| **Classical PRNG Baseline** | 1,024 draws via `random.randint(0, 1)` | ~50% `0` / ~50% `1` | Matches bulk distribution, but relies on a deterministic algorithm |
| **3-Qubit Quantum Dice** | 600 valid rolls (rejecting `110`, `111`) | ~100 hits per face (`1`–`6`) | Avoids modulo (`% 6`) bias for a uniform $1/6$ face distribution |

---

## Quick Start

### Run in Google Colab
Click the **Open in Colab** badge at the top of this README to inspect and run all cells directly in your browser.

### Run Locally
```bash
git clone [https://github.com/Faizanakacoder/Quantum-RNG-Dice-Qiskit.git](https://github.com/Faizanakacoder/Quantum-RNG-Dice-Qiskit.git)
cd Quantum-RNG-Dice-Qiskit
pip install -r requirements.txt
python src/qrng_simulator.py
```

---

## References & Acknowledgments
- **IBM Quantum Documentation & Qiskit SDK:** Circuit construction, `AerSimulator`, and visualization primitives.
- **Qiskit Community Tutorials:** *Random Number Generation* (`random_number_generation.ipynb`).
- **Program Mentors:** Developed for the Quantum Computing Virtual Internship organized by **IBM**, **1M1B (1 Million for 1 Billion)**, and **Edunet Foundation**.

---

## Author
**Faizan Firoz Shah**  
T.Y. B.Tech Computer Engineering | Godavari College of Engineering, Jalgaon  
GitHub: [@Faizanakacoder](https://github.com/Faizanakacoder)
