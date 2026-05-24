import time


def benchmark_solver(solver, Q):

    start = time.time()

    solution, energy, history = solver.solve(Q)

    runtime = time.time() - start

    return {
        "solution": solution,
        "energy": energy,
        "runtime": runtime,
        "history": history
    }