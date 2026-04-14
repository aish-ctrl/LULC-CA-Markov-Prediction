# 🌍 LULC Prediction using CA-Markov Model

## 📌 Project Overview

This project predicts future **Land Use Land Cover (LULC)** changes for **Bengaluru city** using a **Cellular Automata (CA) - Markov model**. It leverages multi-year satellite-derived raster data (2015–2025) to model land transitions and forecast future maps.

📍 **Study Area:** Bengaluru, Karnataka
📅 **Predictions:**

* After 10 years → **2035**
* After 20 years → **2045**

---

## 🧭 Workflow

QGIS (Data Preprocessing)
→ Python (Load Rasters)
→ Transition Matrix Computation
→ Markov Model
→ Cellular Automata
→ Prediction (2035 & 2045)
→ Visualization & Analysis

---

## 📂 Project Structure

```
LULC-CA-Markov-Prediction/
│
├── data/                # Input raster files (2015, 2020, 2025)
├── output/              # Predicted rasters (2035, 2045)
├── scripts/             # Core implementation
│   ├── load_data.py
│   ├── transition_matrix.py
│   ├── markov_model.py
│   ├── cellular_automata.py
│   └── predict.py
│
├── requirements.txt
└── README.md
```

---

## 🧪 Classes Used

| Value | Class       | Color  |
| ----- | ----------- | ------ |
| 0     | Built-up    | Red    |
| 1     | Agriculture | Yellow |
| 2     | Water       | Blue   |
| 3     | Vegetation  | Green  |
| 4     | Barren      | Brown  |

---

## 🚀 How to Run

### 1. Install dependencies

```
pip install -r requirements.txt
```

### 2. Run prediction

```
python scripts/predict.py
```

---

## 📊 Outputs

* `predicted_2035.tif` → 10-year forecast
* `predicted_2045.tif` → 20-year forecast
* Transition Matrix Visualization

---

## 🔥 Features

✔ Multi-year transition modeling (2015–2025)
✔ CA-Markov-based prediction
✔ Spatial smoothing using Cellular Automata
✔ Geo-spatial visualization of land transitions
✔ City-level analysis (Bengaluru)

---

## 📈 Future Improvements

* Accuracy assessment using Kappa coefficient
* Advanced CA neighborhood rules
* Integration with deep learning models
* Web-based visualization dashboard

---

## 👩‍💻 Author

**Aishwarya B C**
Data Science Engineering Student
Dayanand Sagar College of Engineering
Bengaluru, Karnataka

---
