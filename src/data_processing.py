import pandas as pd
import geopandas as gpd
from shapely.geometry import Point

def load_data(csv_file, shapefile):
    """
    Load CSV and shapefile and return a GeoDataFrame.
    """
    taxi_data = pd.read_csv(csv_file)
    tracts = gpd.read_file(shapefile)
    
    # Create geometry column for geospatial analysis
    geometry = [Point(xy) for xy in zip(taxi_data.pickup_longitude, taxi_data.pickup_latitude)]
    gdf = gpd.GeoDataFrame(taxi_data, geometry=geometry, crs="EPSG:4326")
    
    return gdf, tracts

if __name__ == "__main__":
    print("Data processing script ready!")
