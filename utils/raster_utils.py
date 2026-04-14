import rasterio
import numpy as np

def read_raster(path):
    with rasterio.open(path) as src:
        data = src.read(1)
        profile = src.profile
    return data, profile


def write_raster(path, data, profile):
    profile.update(dtype=rasterio.uint8, count=1)

    with rasterio.open(path, 'w', **profile) as dst:
        dst.write(data.astype(rasterio.uint8), 1)