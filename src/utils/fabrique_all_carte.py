import os
import folium
import geopandas as gpd
import pandas as pd
import branca

# Define the directory to store the maps
MAPS_DIR = "maps"
if not os.path.exists(MAPS_DIR):
    os.makedirs(MAPS_DIR)

# Function to create maps with progressive colors and legend
def create_map(merged_gdf, stat_column, legend_name, map_name, color_min, color_max):
    m = folium.Map(location=[46.603354, 1.888334], zoom_start=6)

    # Create a color scale
    colormap = branca.colormap.LinearColormap(
        colors=['red', 'orange', 'green'],
        vmin=color_min,
        vmax=color_max,
        caption=legend_name  # Legend for the map
    )

    # Add polygons to the map based on the selected stat
    folium.GeoJson(
        merged_gdf,
        style_function=lambda feature: {
            'fillColor': colormap(feature['properties'].get(stat_column)) if pd.notnull(feature['properties'].get(stat_column)) else 'gray',
            'color': 'black',
            'weight': 1,
            'fillOpacity': 0.7,
        },
        tooltip=folium.GeoJsonTooltip(fields=['nom', stat_column], aliases=['Région', legend_name])
    ).add_to(m)

    # Add the legend to the map
    colormap.add_to(m)

    # Save the map in the specified folder
    map_path = os.path.join(MAPS_DIR, map_name)
    m.save(map_path)

# Function to generate maps for a diploma type (master or licence pro)
def generate_maps_for_diploma(data_path, geojson_path, diploma_type):
    # Load the CSV data
    data = pd.read_csv(data_path)

    # Load the GeoJSON data
    gdf = gpd.read_file(geojson_path)

    # Merge the CSV data with GeoJSON
    merged_gdf = gdf.merge(data, left_on='nom', right_on='Region')

    # Create the salary map
    create_map(
        merged_gdf=merged_gdf,
        stat_column='Salaire',
        legend_name=f'Salaire Médian ({diploma_type})',
        map_name=f'carte_salaire_{diploma_type}.html',
        color_min=data['Salaire'].min(),
        color_max=data['Salaire'].max()
    )

    # Create the unemployment map
    create_map(
        merged_gdf=merged_gdf,
        stat_column='Taux_Chomage',
        legend_name=f'Taux de Chômage ({diploma_type})',
        map_name=f'carte_chomage_{diploma_type}.html',
        color_min=data['Taux_Chomage'].min(),
        color_max=data['Taux_Chomage'].max()
    )

    # Create the women participation map
    create_map(
        merged_gdf=merged_gdf,
        stat_column='Pourcentage_Femmes',
        legend_name=f'Part des Femmes ({diploma_type})',
        map_name=f'carte_femmes_{diploma_type}.html',
        color_min=data['Pourcentage_Femmes'].min(),
        color_max=data['Pourcentage_Femmes'].max()
    )


# Generate maps for Licences Professionnelles
generate_maps_for_diploma(
    data_path='data/cleaned/data_region_lpro.csv',
    geojson_path='data/cleaned/region.geojson',
    diploma_type='lpro'
)

# Generate maps for Masters
generate_maps_for_diploma(
    data_path='data/cleaned/data_region.csv',
    geojson_path='data/cleaned/region.geojson',
    diploma_type='master'
)

print("Maps for Licences Pro and Masters have been generated and saved in the 'maps' folder.")
