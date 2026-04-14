import numpy as np

def normalize_matrix(matrix):
    prob_matrix = matrix.copy().astype(float)

    for i in range(len(matrix)):
        row_sum = matrix[i].sum()
        if row_sum != 0:
            prob_matrix[i] /= row_sum

    return prob_matrix