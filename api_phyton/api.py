from flask import Flask, jsonify
from flask import CORS 
import geopandas as gpd
import pandas as pd

app = Flask(__name__)
CORS(app) 

PATH_LOCALIDADES = "../data/localidades.json"
PATH_PARADEROS = "../data/paraderos.geojson"

df_loc = gpd.read_file(PATH_LOCALIDADES)
df_pts = gpd.read_file(PATH_PARADEROS)

@app.route('/fontibon")
           df_loc = gpd.read_file(PATH_LOCALIDADES)
           fontibon = df_loc[df_loc['LocCodigo'] == '09']
           return fontibon.to_json()

@app.route('/sitp')
def get_sitp():
    df_pts = gpd.read_file(PATH_PARADEROS)
    fontibon_pts = df_pts[df_pts['LocCodigo'] == '09']
    return fontibon_pts.to_json()
