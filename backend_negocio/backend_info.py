from flask import Flask, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app) 

@app.route("/info")
def get_info():
    
    return jsonify({
        "nombre": "Fontibón",
        "area": "33.3 km2",
        "codigo": "9",
        "wiki": "https://es.wikipedia.org/wiki/Fontibón"
    })

DB_NEGOCIO = {
    "Zonal": {"color": "#0072bc", "tarifa": "$3.350"},
    "Alimentador": {"color": "#00a650", "tarifa": "$0.00"},
}

@app.route("/detalle_estacion/<path:nombre>", strict_slashes=False)
def detalle_estacion(nombre):
    try:
        
        tipo = "Alimentador" if "ALM" in nombre.upper() else "Zonal"

        info_tipo = DB_NEGOCIO.get(tipo, {"color": "#0072bc", "tarifa": "$3.100"})

        busqueda = nombre.replace(" ", "+").replace("#", "") + "+SITP+Bogota"
        
        link_final = f"https://www.google.com/maps/search/{busqueda}"

        return jsonify({
            "nombre": nombre,
            "tipo": tipo,
            "color": info_tipo["color"],
            "tarifa": info_tipo["tarifa"],
            "horario": "04:00 AM - 11:00 PM",
            "link_externo": link_final,
            "fuente": "Capa de Negocio - Procesamiento RealTime"
        })
    except Exception as e:
        print(f"Error interno detectado: {e}")
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    app.run(port=8080, debug=True)