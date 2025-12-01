import pandas as pd
import geopandas as gpd

gdf = gpd.read_file("data/hanoi_shops.geojson")  # hoặc CSV

# chọn cột và rename
cols = ['name', 'shop', 'brand', 'lon', 'lat']
# nếu file geojson chưa có lon/lat:
gdf['lon'] = gdf.geometry.x
gdf['lat'] = gdf.geometry.y

# Chuẩn hóa tên brand (ví dụ detect Circle K, WinMart etc.)
def detect_brand(name):
    if not isinstance(name, str):
        return None
    s = name.lower()
    if 'circle k' in s or 'circlek' in s:
        return 'Circle K'
    if 'winmart' in s or 'vinmart' in s or 'win mart' in s:
        return 'WinMart'
    if 'bách hóa xanh' in s or 'bach hoa xanh' in s or 'báchhoá xanh' in s:
        return 'Bach Hoa Xanh'
    if '7-eleven' in s or '7 eleven' in s or '7eleven' in s:
        return '7-Eleven'
    if 'gs25' in s:
        return 'GS25'
    return None

gdf['brand'] = gdf['name'].apply(detect_brand)

# Bạn có thể thêm logic tìm brand trong tags
gdf.to_file("data/hanoi_shops_clean.geojson", driver="GeoJSON")
gdf.to_csv("data/hanoi_shops_clean.csv", index=False)
