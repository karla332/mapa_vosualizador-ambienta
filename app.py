import streamlit as st
import geopandas as gpd
import folium
from streamlit_folium import st_folium

# Configuración de página
st.set_page_config(layout="wide")
st.title("🌿 Visualizador Ambiental: Reserva Nacional Alerce Costero")

# 1. Cargar datos (Usando 'data/' como ruta y el nombre 'rios.gpkg')
try:
    reserva = gpd.read_file('data/areas_protegidas.gpkg')
    rios = gpd.read_file('data/rios.gpkg') # <--- Cambiado a rios.gpkg
    especies = gpd.read_file('data/especies.gpkg')
except Exception as e:
    st.error(f"Error al cargar archivos: {e}. Asegúrate de que los archivos estén en la carpeta 'data/'")
    st.stop()

# 2. Mapa base
m = folium.Map(location=[-40.15, -73.55], zoom_start=12, tiles="OpenStreetMap")

# 3. Sidebar
st.sidebar.header("Control de Capas")
ver_rios = st.sidebar.checkbox("Mostrar Red Hídrica", True)
ver_especies = st.sidebar.checkbox("Mostrar Biodiversidad", True)

# Añadir Capas
folium.GeoJson(reserva, name="Reserva", style_function=lambda x: {'fillColor': 'green', 'color': 'black', 'weight': 2}).add_to(m)

if ver_rios:
    folium.GeoJson(rios, name="Ríos", style_function=lambda x: {'color': 'blue', 'weight': 1.5}).add_to(m)

# 4. Especies
if ver_especies:
    for _, row in especies.iterrows():
        nombre = row['common_name']
        color = 'orange' if 'Ranita' in nombre else ('green' if 'Alerce' in nombre else ('brown' if 'Chucao' in nombre else 'gray'))
        
        popup_html = f"""
        <div style="width: 200px;">
            <h4 style="margin: 0;">{nombre}</h4>
            <img src="{row['image_url']}" style="width:100%; border-radius: 8px; margin-top: 5px;">
            <br><br>
            <a href="{row['url']}" target="_blank">Ver en iNaturalist</a>
        </div>
        """
        folium.CircleMarker(
            location=[row.geometry.y, row.geometry.x],
            radius=7, color=color, fill=True, fill_color=color,
            popup=folium.Popup(popup_html, max_width=250)
        ).add_to(m)

st_folium(m, width=900, height=500)
