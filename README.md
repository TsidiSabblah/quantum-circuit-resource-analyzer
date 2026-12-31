Quantum Circuit Resource Analyzer

A Classiq-based study of quantum circuit resource usage and scalability across different circuit architectures.

Project Overview

This project explores how quantum circuit architecture affects logical resource requirements as the number of qubits increases.

Using the Classiq quantum development platform, three circuit architectures were synthesized and analyzed at 4, 8 and 12 qubits.

Circuit Architectures

The experiment compares:

1. GHZ Chain: A sequential entanglement architecture using Hadamard and CNOT gates.
2. Independent Bell Pairs: Multiple independent entangled pairs prepared in parallel.
3. Qubit Superposition: Hadamard gates applied to all qubits to create superposition.

Methodology

Each circuit was synthesized using Classiq. The resulting circuit metrics were extracted and analyzed.

The following resources were examined:

- Circuit width
- Circuit depth
- Single-qubit gate count
- Two-qubit gate count
- Other gate count
- Total gate count
- Gate composition percentages
- Two-qubit gate ratio

The analysis was automated using Python and the results exported as CSV data, a technical report and graphical comparisons.

Key Findings

- GHZ Chain depth increased from 4 to 12 as the qubit count increased from 4 to 12.
- Independent Bell Pairs maintained a depth of 2 across all tested sizes.
- The Superposition circuit maintained a depth of 1.
- The GHZ architecture showed an increasing proportion of two-qubit gates as the circuit size increased.
- Parallel circuit structures demonstrated lower logical depth than the sequential GHZ architecture.

Project Files

- "classiq_resource_analyzer_v5_4.py" — Main analysis program.
- "v5_4_scalability_results.csv" — Structured numerical results.
- "v5_4_scalability_report.txt" — Detailed technical report.
- "v5_4_depth_scalability.png" — Circuit depth comparison.
- "v5_4_gate_scalability.png" — Gate scalability comparison.
- "v5_4_two_qubit_scalability.png" — Two-qubit gate comparison.
- "v5_4_gate_composition.png" — Gate composition comparison.

Technical Limitations

- The experiment compares circuits that prepare different quantum states. It is an architectural scalability comparison, not an equivalent-circuit optimization test.
- Gate classification depends on recognized gate-name lists.
- The reported metrics describe synthesized logical circuits.
- They do not directly measure physical execution time, hardware noise or error rates.
- The experiment covers circuit sizes of 4, 8 and 12 qubits.

Reproducibility and Setup

Requirements

- Python
- A Classiq account and access to the Classiq platform
- Internet connection for Classiq synthesis
- The Python dependencies listed in "requirements.txt"

Installation

Clone the repository:

git clone https://github.com/TsidiSabblah/quantum-circuit-resource-analyzer.git
cd quantum-circuit-resource-analyzer

Install the dependencies:

pip install -r requirements.txt

Execution

Run the analyzer:

python classiq_resource_analyzer_v5_4.py

The program synthesizes the registered quantum circuits, extracts resource metrics and generates the analysis outputs.

Tested Environment

- Classiq SDK: 1.42.1
- Matplotlib: 3.11.2

Note: Running the synthesis requires appropriate Classiq platform access and authentication.

Technologies

- Python
- Classiq
- Quantum circuit synthesis
- Circuit resource analysis
- Matplotlib
- CSV-based data analysis

Author

TsidiSabblah

GitHub: https://github.com/TsidiSabblah
