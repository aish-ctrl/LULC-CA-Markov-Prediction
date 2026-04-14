import os
from utils.raster_utils import read_raster

def load_rasters(data_folder):
    rasters = []
    years = []

    files = sorted(os.listdir(data_folder))

    for file in files:
        if file.endswith(".tif"):
            year = int(file.split("_")[1].split(".")[0])
            path = os.path.join(data_folder, file)

            data, profile = read_raster(path)

            rasters.append(data)
            years.append(year)

    return rasters, years, profile