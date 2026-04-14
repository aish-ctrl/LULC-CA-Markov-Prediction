import numpy as np
import os


def get_year_from_filename(filename):
    """
    Extract year from filename like final_2015.tif
    """
    return int(filename.split("_")[1].split(".")[0])


def get_sorted_raster_files(folder_path):
    """
    Returns sorted list of raster file paths based on year
    """
    files = [f for f in os.listdir(folder_path) if f.endswith(".tif")]

    files.sort(key=lambda x: get_year_from_filename(x))

    return [os.path.join(folder_path, f) for f in files]


def validate_raster_values(raster, num_classes=5):
    """
    Ensure raster contains only valid class values (0–4)
    """
    unique_vals = np.unique(raster)

    for val in unique_vals:
        if val >= num_classes:
            raise ValueError(f"Invalid class value found: {val}")

    return True


def check_same_shape(rasters):
    """
    Ensure all rasters have same shape
    """
    shapes = [r.shape for r in rasters]

    if len(set(shapes)) != 1:
        raise ValueError("Rasters have different shapes!")

    return True


def print_raster_info(rasters, years):
    """
    Print summary of loaded rasters
    """
    print("\n📊 Raster Summary:")
    for r, y in zip(rasters, years):
        print(f"Year {y}: Shape = {r.shape}, Unique values = {np.unique(r)}")