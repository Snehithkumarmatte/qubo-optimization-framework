import numpy as np
import networkx as nx


def generate_graph(nodes=20, probability=0.3):

    G = nx.erdos_renyi_graph(nodes, probability)

    return G


def maxcut_qubo(graph):

    n = graph.number_of_nodes()

    Q = np.zeros((n, n))

    for i, j in graph.edges():

        Q[i][i] -= 1
        Q[j][j] -= 1

        Q[i][j] += 2
        Q[j][i] += 2

    return Q