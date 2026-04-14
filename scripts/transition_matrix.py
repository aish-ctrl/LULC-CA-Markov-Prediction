import numpy as np

NUM_CLASSES = 5  # 0–4

def compute_transition_matrix(rasters):
    matrix = np.zeros((NUM_CLASSES, NUM_CLASSES))

    for i in range(len(rasters) - 1):
        current = rasters[i].flatten()
        next_ = rasters[i + 1].flatten()

        for c, n in zip(current, next_):
            if c < NUM_CLASSES and n < NUM_CLASSES:
                matrix[int(c), int(n)] += 1

    return matrix