import matplotlib.pyplot as plt


def plot_convergence(histories, labels):

    plt.figure(figsize=(10, 6))

    for history, label in zip(histories, labels):

        plt.plot(history, label=label)

    plt.xlabel("Iterations")
    plt.ylabel("Energy")
    plt.title("Optimization Convergence")

    plt.legend()

    plt.grid(True)

    plt.show()