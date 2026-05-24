from utils.qubo_utils import (
    compute_qubo_energy,
    random_binary_solution,
    flip_bit
)


class HillClimbingSolver:

    def __init__(self, iterations=3000):

        self.iterations = iterations

    def solve(self, Q):

        n = len(Q)

        current = random_binary_solution(n)

        current_energy = compute_qubo_energy(current, Q)

        best = current.copy()

        history = []

        for _ in range(self.iterations):

            neighbor = flip_bit(current)

            neighbor_energy = compute_qubo_energy(
                neighbor,
                Q
            )

            if neighbor_energy < current_energy:

                current = neighbor
                current_energy = neighbor_energy

                best = current.copy()

            history.append(current_energy)

        return best, current_energy, history