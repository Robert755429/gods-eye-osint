from flask import Blueprint, jsonify
import requests

flights_bp = Blueprint('flights', __name__)

@flights_bp.route("/api/flights")
def get_flights():
    try:
        # Recupera dati reali pubblici ADS-B (area Europa per prestazioni ottimali)
        url = "https://opensky-network.org/api/states/all?lamin=35.0&lomin=-10.0&lamax=60.0&lomax=30.0"
        response = requests.get(url, timeout=8)
        if response.status_code == 200:
            data = response.json()
            states = data.get("states") or []
            flights = []
            for s in states[:60]:
                if s[5] is not None and s[6] is not None:
                    flights.append({
                        "icao": s[0],
                        "callsign": (s[1] or "N/D").strip(),
                        "origin": s[2],
                        "lon": s[5],
                        "lat": s[6],
                        "altitude": s[7] or 0,
                        "velocity": s[9] or 0,
                        "heading": s[10] or 0
                    })
            return jsonify(flights)
    except Exception as e:
        print(f"Errore API voli: {e}")
    return jsonify([])
