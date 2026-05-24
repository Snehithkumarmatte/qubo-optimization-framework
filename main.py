from problems.maxcut import (
    generate_graph,
    maxcut_qubo
)

from solvers.simulated_annealing import (
    SimulatedAnnealingSolver
)

from solvers.hill_climbing import (
    HillClimbingSolver
)

from solvers.genetic_algorithm import (
    GeneticAlgorithmSolver
)

from benchmarks.benchmark import benchmark_solver

from visualization.convergence import (
    plot_convergence
)

print("\nGenerating MaxCut QUBO Problem...\n")

graph = generate_graph()

Q = maxcut_qubo(graph)

# Initialize Solvers
sa_solver = SimulatedAnnealingSolver()

hc_solver = HillClimbingSolver()

ga_solver = GeneticAlgorithmSolver()

print("Running Simulated Annealing...")

sa_result = benchmark_solver(sa_solver, Q)

print("Running Hill Climbing...")

hc_result = benchmark_solver(hc_solver, Q)

print("Running Genetic Algorithm...")

ga_result = benchmark_solver(ga_solver, Q)

print("\n========== RESULTS ==========\n")

print(
    f"Simulated Annealing Energy: "
    f"{sa_result['energy']:.2f}"
)

print(
    f"SA Runtime: "
    f"{sa_result['runtime']:.4f} sec"
)

print()

print(
    f"Hill Climbing Energy: "
    f"{hc_result['energy']:.2f}"
)

print(
    f"HC Runtime: "
    f"{hc_result['runtime']:.4f} sec"
)

print()

print(
    f"Genetic Algorithm Energy: "
    f"{ga_result['energy']:.2f}"
)

print(
    f"GA Runtime: "
    f"{ga_result['runtime']:.4f} sec"
)

plot_convergence(
    [
        sa_result["history"],
        hc_result["history"],
        ga_result["history"]
    ],
    [
        "Simulated Annealing",
        "Hill Climbing",
        "Genetic Algorithm"
    ]
)