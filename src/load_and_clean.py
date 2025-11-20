import pandas as pd
import geopandas as gpd
from shapely.geometry import Point

def load_taxi_data(csv_file):
    """
    Load raw taxi CSV and convert to a geospatial dataframe.
    """
    df = pd.read_csv(csv_file)

    # Drop missing or invalid coordinates
    df = df.dropna(subset=["pickup_latitude", "pickup_longitude"])
    df = df[(df["pickup_longitude"] != 0) & (df["pickup_latitude"] != 0)]

    # Create geometry column
    geometry = [Point(xy) for xy in zip(df.pickup_longitude, df.pickup_latitude)]
    gdf = gpd.GeoDataFrame(df, geometry=geometry, crs="EPSG:4326")

    return gdf

def clean_geodata(gdf):
    """
    Perform quality checks and remove invalid geometries.
    """
    gdf = gdf[gdf.geometry.is_valid]
    gdf = gdf[gdf.geometry.notnull()]

    # Remove extreme outliers using bounding box for NYC
    min_lon, max_lon = -75, -70
    min_lat, max_lat = 40, 42

    gdf = gdf[
        (gdf.geometry.x > min_lon) & (gdf.geometry.x < max_lon) &
        (gdf.geometry.y > min_lat) & (gdf.geometry.y < max_lat)
    ]

    return gdf

if __name__ == "__main__":
    print("Load & clean module ready!")
