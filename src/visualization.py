import folium
import geopandas as gpd

def plot_map(gdf, map_file="map.html"):
    m = folium.Map(location=[40.7128, -74.0060], zoom_start=12)
    for point in gdf.sample(100).geometry:
        folium.CircleMarker([point.y, point.x], radius=1, color='blue').add_to(m)
    m.save(map_file)
    print(f"Map saved to {map_file}")

if __name__ == "__main__":
    print("Visualization script ready!")
