from classiq import *
import matplotlib.pyplot as plt
import csv
from datetime import datetime
from pathlib import Path

# ==================================================
# QUANTUM RESOURCE ANALYZER V5.4
# Scalability Analysis: 4, 8 and 12 Qubits
# ==================================================

OUTPUT_DIR = Path(__file__).parent

SINGLE_QUBIT_GATES = {
    "H", "X", "Y", "Z", "RX", "RY", "RZ",
    "S", "T", "SDG", "TDG",
    "U", "U1", "U2", "U3"
}

TWO_QUBIT_GATES = {
    "CX", "CNOT", "CZ", "SWAP",
    "CY", "CH", "CRX", "CRY",
    "CRZ", "CP"
}


# ==================================================
# 4-QUBIT CIRCUITS
# ==================================================

@qfunc
def ghz4(res: Output[QArray[QBit, 4]]):
    allocate(res)
    H(res[0])

    for i in range(3):
        CX(res[i], res[i + 1])


@qfunc
def bell4(res: Output[QArray[QBit, 4]]):
    allocate(res)

    H(res[0])
    H(res[2])

    CX(res[0], res[1])
    CX(res[2], res[3])


@qfunc
def super4(res: Output[QArray[QBit, 4]]):
    allocate(res)

    for i in range(4):
        H(res[i])


# ==================================================
# 8-QUBIT CIRCUITS
# ==================================================

@qfunc
def ghz8(res: Output[QArray[QBit, 8]]):
    allocate(res)
    H(res[0])

    for i in range(7):
        CX(res[i], res[i + 1])


@qfunc
def bell8(res: Output[QArray[QBit, 8]]):
    allocate(res)

    for i in range(0, 8, 2):
        H(res[i])

    for i in range(0, 8, 2):
        CX(res[i], res[i + 1])


@qfunc
def super8(res: Output[QArray[QBit, 8]]):
    allocate(res)

    for i in range(8):
        H(res[i])


# ==================================================
# 12-QUBIT CIRCUITS
# ==================================================

@qfunc
def ghz12(res: Output[QArray[QBit, 12]]):
    allocate(res)
    H(res[0])

    for i in range(11):
        CX(res[i], res[i + 1])


@qfunc
def bell12(res: Output[QArray[QBit, 12]]):
    allocate(res)

    for i in range(0, 12, 2):
        H(res[i])

    for i in range(0, 12, 2):
        CX(res[i], res[i + 1])


@qfunc
def super12(res: Output[QArray[QBit, 12]]):
    allocate(res)

    for i in range(12):
        H(res[i])


# ==================================================
# CIRCUIT REGISTRY
# ==================================================

CIRCUITS = [
    ("GHZ Chain", 4, ghz4),
    ("Bell Pairs", 4, bell4),
    ("Superposition", 4, super4),

    ("GHZ Chain", 8, ghz8),
    ("Bell Pairs", 8, bell8),
    ("Superposition", 8, super8),

    ("GHZ Chain", 12, ghz12),
    ("Bell Pairs", 12, bell12),
    ("Superposition", 12, super12),
]


# ==================================================
# GATE CLASSIFICATION
# ==================================================

def classify_gates(gates):

    single = 0
    two = 0
    other = 0

    for gate, count in gates.items():

        name = str(gate).upper()

        if name in SINGLE_QUBIT_GATES:
            single += count

        elif name in TWO_QUBIT_GATES:
            two += count

        else:
            other += count

    total = single + two + other

    return {
        "single_qubit": single,
        "two_qubit": two,
        "other": other,

        "single_percentage":
            single / total * 100 if total else 0,

        "two_percentage":
            two / total * 100 if total else 0,

        "other_percentage":
            other / total * 100 if total else 0,

        "two_qubit_ratio":
            two / total if total else 0
    }


# ==================================================
# AUTOMATIC CIRCUIT ANALYSIS
# ==================================================

def analyse_circuit(name, qubits, circuit_function):

    print(f"\nAnalysing {name} - {qubits} qubits")

    # Correct Classiq entry-point pattern:
    # The function passed to synthesize must be named main.

    if qubits == 4:

        @qfunc
        def main(res: Output[QArray[QBit, 4]]):
            circuit_function(res)

    elif qubits == 8:

        @qfunc
        def main(res: Output[QArray[QBit, 8]]):
            circuit_function(res)

    elif qubits == 12:

        @qfunc
        def main(res: Output[QArray[QBit, 12]]):
            circuit_function(res)

    else:
        raise ValueError("Unsupported qubit count")

    qprog = synthesize(main)

    metrics = get_circuit_metrics(qprog)

    gates = dict(metrics.count_ops)

    composition = classify_gates(gates)

    result = {
        "name": name,
        "qubits": qubits,
        "width": metrics.width,
        "depth": metrics.depth,
        "gates": gates,
        "total_gates": sum(gates.values()),
        **composition
    }

    print("Synthesis successful.")
    print(f"Width: {result['width']}")
    print(f"Depth: {result['depth']}")
    print(f"Gate composition: {gates}")
    print(f"Single-qubit gates: {result['single_qubit']}")
    print(f"Two-qubit gates: {result['two_qubit']}")
    print(f"Other gates: {result['other']}")
    print(f"Total gates: {result['total_gates']}")

    return result


# ==================================================
# RESOURCE COMPARISON
# ==================================================

def compare_results(results):

    print("\n")
    print("=" * 100)
    print("QUANTUM CIRCUIT SCALABILITY ANALYSIS")
    print("=" * 100)

    print(
        f"{'Circuit':20}"
        f"{'Qubits':>8}"
        f"{'Width':>8}"
        f"{'Depth':>8}"
        f"{'Single':>10}"
        f"{'Two-Q':>10}"
        f"{'Other':>10}"
        f"{'Total':>10}"
    )

    print("-" * 100)

    for r in results:

        print(
            f"{r['name']:20}"
            f"{r['qubits']:>8}"
            f"{r['width']:>8}"
            f"{r['depth']:>8}"
            f"{r['single_qubit']:>10}"
            f"{r['two_qubit']:>10}"
            f"{r['other']:>10}"
            f"{r['total_gates']:>10}"
        )

    print("-" * 100)

    rankings = [
        ("Lowest depth", "depth"),
        ("Fewest total gates", "total_gates"),
        ("Fewest two-qubit gates", "two_qubit")
    ]

    for title, key in rankings:

        minimum = min(r[key] for r in results)

        print(f"\n{title} ({minimum}):")

        for r in results:
            if r[key] == minimum:
                print(f"- {r['name']} - {r['qubits']} qubits")


# ==================================================
# SCALABILITY CHARTS
# ==================================================

def generate_charts(results):

    sizes = [4, 8, 12]

    circuit_types = [
        "GHZ Chain",
        "Bell Pairs",
        "Superposition"
    ]

    chart_metrics = [
        (
            "depth",
            "Circuit Depth vs Qubit Count",
            "Circuit Depth",
            "v5_4_depth_scalability.png"
        ),
        (
            "total_gates",
            "Total Gates vs Qubit Count",
            "Total Gates",
            "v5_4_gate_scalability.png"
        ),
        (
            "two_qubit",
            "Two-Qubit Gates vs Qubit Count",
            "Two-Qubit Gates",
            "v5_4_two_qubit_scalability.png"
        )
    ]

    for metric, title, ylabel, filename in chart_metrics:

        plt.figure()

        for circuit in circuit_types:

            selected = [
                r for r in results
                if r["name"] == circuit
            ]

            values = [r[metric] for r in selected]

            plt.plot(
                sizes,
                values,
                marker="o",
                label=circuit
            )

        plt.title(title)
        plt.xlabel("Number of Qubits")
        plt.ylabel(ylabel)
        plt.xticks(sizes)
        plt.legend()
        plt.grid(True)
        plt.tight_layout()

        plt.savefig(OUTPUT_DIR / filename)
        plt.close()

    # Gate composition chart

    labels = [
        f"{r['name']}\n{r['qubits']} qubits"
        for r in results
    ]

    single = [r["single_qubit"] for r in results]
    two = [r["two_qubit"] for r in results]
    other = [r["other"] for r in results]

    positions = list(range(len(results)))

    plt.figure(figsize=(12, 6))

    plt.bar(positions, single, label="Single-qubit")
    plt.bar(
        positions,
        two,
        bottom=single,
        label="Two-qubit"
    )

    bottom = [
        single[i] + two[i]
        for i in range(len(results))
    ]

    plt.bar(
        positions,
        other,
        bottom=bottom,
        label="Other / unclassified"
    )

    plt.title("Gate Composition Across Circuit Sizes")
    plt.ylabel("Number of Gates")
    plt.xticks(
        positions,
        labels,
        rotation=45,
        ha="right"
    )

    plt.legend()
    plt.tight_layout()

    plt.savefig(
        OUTPUT_DIR / "v5_4_gate_composition.png"
    )

    plt.close()

    print("\nFour scalability charts generated successfully.")


# ==================================================
# CSV REPORT
# ==================================================

def generate_csv_report(results):

    csv_path = OUTPUT_DIR / "v5_4_scalability_results.csv"

    with open(
        csv_path,
        "w",
        newline="",
        encoding="utf-8"
    ) as file:

        writer = csv.writer(file)

        writer.writerow([
            "Circuit",
            "Qubits",
            "Width",
            "Depth",
            "Single-Qubit Gates",
            "Two-Qubit Gates",
            "Other Gates",
            "Total Gates",
            "Single-Qubit %",
            "Two-Qubit %",
            "Other %",
            "Two-Qubit Ratio"
        ])

        for r in results:

            writer.writerow([
                r["name"],
                r["qubits"],
                r["width"],
                r["depth"],
                r["single_qubit"],
                r["two_qubit"],
                r["other"],
                r["total_gates"],
                round(r["single_percentage"], 2),
                round(r["two_percentage"], 2),
                round(r["other_percentage"], 2),
                round(r["two_qubit_ratio"], 4)
            ])

    print(f"\nCSV report saved: {csv_path}")


# ==================================================
# TEXT REPORT
# ==================================================

def generate_text_report(results):

    txt_path = OUTPUT_DIR / "v5_4_scalability_report.txt"

    with open(txt_path, "w", encoding="utf-8") as file:

        file.write("QUANTUM CIRCUIT SCALABILITY ANALYSIS\n")
        file.write("=" * 60 + "\n")

        file.write("Analyzer Version: 5.4\n")
        file.write(f"Generated: {datetime.now()}\n\n")

        file.write("CIRCUIT RESULTS\n")
        file.write("-" * 60 + "\n\n")

        for r in results:

            file.write(f"Circuit: {r['name']}\n")
            file.write(f"Qubit count: {r['qubits']}\n")
            file.write(f"Width: {r['width']}\n")
            file.write(f"Depth: {r['depth']}\n")
            file.write(f"Gate composition: {r['gates']}\n")

            file.write(
                f"Single-qubit gates: {r['single_qubit']} "
                f"({r['single_percentage']:.2f}%)\n"
            )

            file.write(
                f"Two-qubit gates: {r['two_qubit']} "
                f"({r['two_percentage']:.2f}%)\n"
            )

            file.write(
                f"Other gates: {r['other']} "
                f"({r['other_percentage']:.2f}%)\n"
            )

            file.write(f"Total gates: {r['total_gates']}\n")

            file.write("-" * 45 + "\n")

        file.write("\nTECHNICAL LIMITATIONS\n")
        file.write("-" * 45 + "\n")

        file.write(
            "This experiment compares three circuit architectures "
            "at 4, 8 and 12 qubits.\n\n"
        )

        file.write(
            "The circuits prepare different quantum states. "
            "This is an architectural scalability comparison, "
            "not an equivalent-circuit optimisation test.\n\n"
        )

        file.write(
            "Gate classification is based on recognized gate-name "
            "lists. Unrecognized gates are classified as other.\n\n"
        )

        file.write(
            "The metrics describe synthesized logical circuits. "
            "They do not directly measure physical execution time, "
            "hardware noise or error rates.\n"
        )

    print(f"Text report saved: {txt_path}")


# ==================================================
# MAIN PROGRAM
# ==================================================

def main():

    results = []

    print("\nQUANTUM RESOURCE ANALYZER V5.4")
    print("=" * 60)

    for name, qubits, circuit_function in CIRCUITS:

        result = analyse_circuit(
            name,
            qubits,
            circuit_function
        )

        results.append(result)

    compare_results(results)

    generate_charts(results)

    generate_csv_report(results)

    generate_text_report(results)

    print("\n" + "=" * 60)
    print("ALL ANALYSIS TASKS COMPLETED SUCCESSFULLY.")
    print("=" * 60)


if __name__ == "__main__":
    main()