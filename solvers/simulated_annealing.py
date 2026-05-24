import numpy as np
import math

from utils.qubo_utils import (
    compute_qubo_energy,
    random_binary_solution,
    flip_bit
)


class SimulatedAnnealingSolver:

    def __init__(
        self,
        temperature=100,
        cooling_rate=0.995,
        iterations=5000
    ):

        self.temperature = temperature
        self.cooling_rate = cooling_rate
        self.iterations = iterations

    def solve(self, Q):

        n = len(Q)

        current = random_binary_solution(n)

        current_energy = compute_qubo_energy(current, Q)

        best = current.copy()
        best_energy = current_energy

        history = []

        temp = self.temperature

        for _ in range(self.iterations):

            neighbor = flip_bit(current)

            neighbor_energy = compute_qubo_energy(
                neighbor,
                Q
            )

            delta = neighbor_energy - current_energy

            if delta < 0 or np.random.rand() < math.exp(-delta / temp):

                current = neighbor
                current_energy = neighbor_energy

            if current_energy < best_energy:

                best = current.copy()
                best_energy = current_energy

            history.append(best_energy)

            temp *= self.cooling_rate

        return best, best_energy, history