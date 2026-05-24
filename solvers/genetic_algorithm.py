import numpy as np

from utils.qubo_utils import compute_qubo_energy


class GeneticAlgorithmSolver:

    def __init__(
        self,
        population_size=50,
        generations=200,
        mutation_rate=0.05
    ):

        self.population_size = population_size
        self.generations = generations
        self.mutation_rate = mutation_rate

    def initialize_population(self, n):

        return np.random.randint(
            0,
            2,
            size=(self.population_size, n)
        )

    def fitness(self, individual, Q):

        return -compute_qubo_energy(individual, Q)

    def crossover(self, p1, p2):

        point = np.random.randint(1, len(p1)-1)

        child = np.concatenate([
            p1[:point],
            p2[point:]
        ])

        return child

    def mutate(self, individual):

        for i in range(len(individual)):

            if np.random.rand() < self.mutation_rate:

                individual[i] = 1 - individual[i]

        return individual

    def solve(self, Q):

        n = len(Q)

        population = self.initialize_population(n)

        best_energy = float('inf')

        best_solution = None

        history = []

        for _ in range(self.generations):

            fitness_scores = np.array([
                self.fitness(ind, Q)
                for ind in population
            ])

            idx = np.argsort(fitness_scores)[-10:]

            selected = population[idx]

            next_population = []

            while len(next_population) < self.population_size:

                p1 = selected[
                    np.random.randint(len(selected))
                ]

                p2 = selected[
                    np.random.randint(len(selected))
                ]

                child = self.crossover(p1, p2)

                child = self.mutate(child)

                next_population.append(child)

            population = np.array(next_population)

            energies = [
                compute_qubo_energy(ind, Q)
                for ind in population
            ]

            min_idx = np.argmin(energies)

            if energies[min_idx] < best_energy:

                best_energy = energies[min_idx]

                best_solution = population[min_idx]

            history.append(best_energy)

        return best_solution, best_energy, history