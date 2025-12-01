from flask import Flask, render_template, request
import folium
import geopandas as gpd

app = Flask(__name__)

# load data once
gdf = gpd.read_file("data/hanoi_shops.geojson")

@app.route('/')
def index():
    brand = request.args.get('brand', None)

    # filter
    if brand:
        df = gdf[gdf['brand'] == brand]
    else:
        df = gdf

    center = [21.0285, 105.8542]
    m = folium.Map(location=center, zoom_start=12)

    # marker cluster
    from folium.plugins import MarkerCluster
    cluster = MarkerCluster().add_to(m)

    brand_color = {
        'Circle K': 'red',
        'WinMart': 'green',
        'Bach Hoa Xanh': 'darkgreen',
        '7-Eleven': 'orange',
        'GS25': 'purple',
        None: 'blue'
    }

    for _, r in df.iterrows():
        folium.Marker(
            location=[r['lat'], r['lon']],
            popup=folium.Popup(f"<b>{r.get('name','No name')}</b><br>Brand: {r.get('brand','Unknown')}", max_width=300),
            icon=folium.Icon(color=brand_color.get(r['brand'], 'blue'), icon='shopping-cart', prefix='fa')
        ).add_to(cluster)

    # render map as html string element
    folium_map = m._repr_html_()
    return render_template('layout.html', folium_map=folium_map)

if __name__ == '__main__':
    app.run(debug=True)
