import numpy as np


def generate_knapsack_problem(n_items=20):

    weights = np.random.randint(1, 15, size=n_items)

    values = np.random.randint(10, 100, size=n_items)

    capacity = int(weights.sum() * 0.4)

    return weights, values, capacity


def knapsack_qubo(weights, values, capacity, penalty=10):

    n = len(weights)

    Q = np.zeros((n, n))

    for i in range(n):
        Q[i][i] = -values[i] + penalty * (weights[i] ** 2)

    for i in range(n):
        for j in range(i + 1, n):
            Q[i][j] += penalty * weights[i] * weights[j]

    return Q