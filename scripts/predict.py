import os
import sys
import numpy as np

# Add project root
sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from scripts.load_data import load_rasters
from scripts.transition_matrix import compute_transition_matrix
from utils.raster_utils import write_raster
from scripts.visualization import plot_transition_matrix

# ==============================
# CONSTANTS
# ==============================
NUM_CLASSES = 5

# 🔥 VALUE REMAPPING
VALUE_MAP = {
    27: 0,
    29: 1,
    150: 2,
    241: 3,
    249: 4
}

# ==============================
# PATHS
# ==============================
BASE_DIR = os.path.dirname(os.path.dirname(__file__))
DATA_FOLDER = os.path.join(BASE_DIR, "data")
OUTPUT_FOLDER = os.path.join(DATA_FOLDER, "output")

os.makedirs(OUTPUT_FOLDER, exist_ok=True)

# ==============================
# REMAP FUNCTION
# ==============================
def remap_raster(raster):
    remapped = np.full_like(raster, 255)

    for original, new in VALUE_MAP.items():
        remapped[raster == original] = new

    return remapped

# ==============================
# NORMALIZE MATRIX
# ==============================
def normalize_matrix(matrix):
    prob_matrix = matrix.astype(float)

    for i in range(len(prob_matrix)):
        row_sum = np.sum(prob_matrix[i])

        if row_sum == 0:
            prob_matrix[i] = np.ones(NUM_CLASSES) / NUM_CLASSES
        else:
            prob_matrix[i] = prob_matrix[i] / row_sum

    return prob_matrix

# ==============================
# LOAD DATA
# ==============================
print("🚀 Loading rasters...")
rasters, years, profile = load_rasters(DATA_FOLDER)
print(f"Loaded years: {years}")

# 🔥 REMAP
rasters = [remap_raster(r) for r in rasters]

for i, r in enumerate(rasters):
    print(f"Raster {i} unique:", np.unique(r))

# ==============================
# TRANSITION MATRIX
# ==============================
print("📊 Computing transition matrix...")
matrix = compute_transition_matrix(rasters)

# ==============================
# NORMALIZE
# ==============================
print("🔄 Normalizing...")
prob_matrix = normalize_matrix(matrix)

plot_transition_matrix(prob_matrix)

# ==============================
# 🔥 CLEAN PREDICTION (NO RANDOM)
# ==============================
def predict_next(raster, prob_matrix):
    flat = raster.flatten()
    predicted = np.zeros_like(flat, dtype=np.uint8)

    for i, val in enumerate(flat):

        if 0 <= val < NUM_CLASSES:
            # 🔥 KEY CHANGE: use argmax (most probable class)
            predicted[i] = np.argmax(prob_matrix[int(val)])
        else:
            predicted[i] = 0

    return predicted.reshape(raster.shape)

# ==============================
# PREDICT 2035
# ==============================
print("🔮 Predicting 2035...")
latest = rasters[-1]

pred_2035 = predict_next(latest, prob_matrix)

print("Unique 2035:", np.unique(pred_2035))

write_raster(
    os.path.join(OUTPUT_FOLDER, "predicted_2035.tif"),
    pred_2035,
    profile
)

# ==============================
# PREDICT 2045
# ==============================
print("🔮 Predicting 2045...")

pred_2045 = predict_next(pred_2035, prob_matrix)

print("Unique 2045:", np.unique(pred_2045))

write_raster(
    os.path.join(OUTPUT_FOLDER, "predicted_2045.tif"),
    pred_2045,
    profile
)

print("✅ DONE — Clean prediction generated!")