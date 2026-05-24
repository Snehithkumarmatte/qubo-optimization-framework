import numpy as np


def compute_qubo_energy(solution, Q):

    x = np.array(solution)

    return x.T @ Q @ x


def random_binary_solution(n):

    return np.random.randint(0, 2, size=n)


def flip_bit(solution):

    neighbor = solution.copy()

    idx = np.random.randint(len(solution))

    neighbor[idx] = 1 - neighbor[idx]

    return neighbor