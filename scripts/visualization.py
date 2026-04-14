import matplotlib.pyplot as plt
import numpy as np

def plot_transition_matrix(matrix):
    plt.imshow(matrix, cmap='viridis')
    plt.colorbar()
    plt.title("Transition Matrix")
    plt.xlabel("To Class")
    plt.ylabel("From Class")
    plt.show()


def plot_class_distribution(raster, title="Class Distribution"):
    values, counts = np.unique(raster, return_counts=True)

    plt.bar(values, counts)
    plt.title(title)
    plt.xlabel("Class")
    plt.ylabel("Pixel Count")
    plt.show()