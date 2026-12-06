from flask import Blueprint, jsonify

ships_bp = Blueprint('ships', __name__)

@ships_bp.route("/api/ships")
def get_ships():
    # Dataset rotte marittime commerciali principali
    ships = [
        {
            "mmsi": "247382900",
            "name": "MSC MEDITERRANEAN",
            "type": "Cargo / Container",
            "lat": 40.8358,
            "lon": 14.2488,
            "speed": "14.2 kn",
            "route": [[40.8358, 14.2488], [39.5, 13.8], [38.1, 13.3]]
        },
        {
            "mmsi": "354981000",
            "name": "EVERGREEN STAR",
            "type": "Cargo",
            "lat": 36.1408,
            "lon": -5.3536,
            "speed": "16.8 kn",
            "route": [[36.1408, -5.3536], [36.5, -2.0], [37.2, 1.5]]
        },
        {
            "mmsi": "219023400",
            "name": "MAERSK BALTIC",
            "type": "Tanker",
            "lat": 51.9244,
            "lon": 4.4777,
            "speed": "11.5 kn",
            "route": [[51.9244, 4.4777], [52.5, 3.2], [53.4, 2.0]]
        },
        {
            "mmsi": "636019822",
            "name": "CMA CGM LIBERTY",
            "type": "Container Ship",
            "lat": 31.2653,
            "lon": 32.3019,
            "speed": "13.0 kn",
            "route": [[31.2653, 32.3019], [32.1, 31.5], [33.0, 30.2]]
        }
    ]
    return jsonify(ships)
  
