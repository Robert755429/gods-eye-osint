from flask import Blueprint, jsonify
import random

cameras_bp = Blueprint('cameras', __name__)

@cameras_bp.route("/api/cameras")
def get_cameras():
    cameras = []
    
    # Basi geografiche globali ed italiane di riferimento
    base_hubs = [
        # Italia - Capoluoghi e principali città
        ("Roma", 41.9028, 12.4964, "Italia"), ("Milano", 45.4642, 9.1900, "Italia"),
        ("Napoli", 40.8518, 14.2681, "Italia"), ("Torino", 45.0703, 7.6869, "Italia"),
        ("Palermo", 38.1157, 13.3615, "Italia"), ("Genova", 44.4056, 8.9463, "Italia"),
        ("Bologna", 44.4949, 11.3426, "Italia"), ("Firenze", 43.7696, 11.2558, "Italia"),
        ("Venezia", 45.4408, 12.3155, "Italia"), ("Verona", 45.4384, 10.9916, "Italia"),
        ("Trieste", 45.6495, 13.7768, "Italia"), ("Bari", 41.1171, 16.8719, "Italia"),
        ("Catania", 37.5079, 15.0830, "Italia"), ("Bologna", 44.4949, 11.3426, "Italia"),
        ("Padova", 45.4064, 11.8768, "Italia"), ("Brescia", 45.5416, 10.2118, "Italia"),
        ("Parma", 44.8015, 10.3279, "Italia"), ("Modena", 44.6471, 10.9252, "Italia"),
        ("Perugia", 43.1107, 12.3908, "Italia"), ("Livorno", 43.5485, 10.3106, "Italia"),
        ("Ravenna", 44.4184, 12.2035, "Italia"), ("Rimini", 44.0678, 12.5695, "Italia"),
        ("Salerno", 40.6824, 14.7681, "Italia"), ("Ferrara", 44.8381, 11.6198, "Italia"),
        ("Reggio Calabria", 38.1113, 15.6473, "Italia"), ("Modena", 44.6471, 10.9252, "Italia"),
        ("Cagliari", 39.2238, 9.1217, "Italia"), ("Trento", 46.0679, 11.1211, "Italia"),
        ("Udine", 46.0643, 13.2371, "Italia"), ("Bolzano", 46.4983, 11.3548, "Italia"),
        
        # Europa e Capitali Mondiali
        ("New York", 40.7128, -74.0060, "Stati Uniti"), ("Los Angeles", 34.0522, -118.2437, "Stati Uniti"),
        ("Chicago", 41.8781, -87.6298, "Stati Uniti"), ("Las Vegas", 36.1147, -115.1728, "Stati Uniti"),
        ("Londra", 51.5074, -0.1278, "Regno Unito"), ("Parigi", 48.8566, 2.3522, "Francia"),
        ("Berlino", 52.5200, 13.4050, "Germania"), ("Madrid", 40.4168, -3.7038, "Spagna"),
        ("Tokyo", 35.6762, 139.6503, "Giappone"), ("Osaka", 34.6937, 135.5022, "Giappone"),
        ("Pechino", 39.9042, 116.4074, "Cina"), ("Shanghai", 31.2304, 121.4737, "Cina"),
        ("Sydney", -33.8688, 151.2093, "Australia"), ("Toronto", 43.6532, -79.3832, "Canada"),
        ("Rio de Janeiro", -22.9068, -43.1729, "Brasile"), ("San Paolo", -23.5505, -46.6333, "Brasile"),
        ("Buenos Aires", -34.6037, -58.3816, "Argentina"), ("Città del Messico", 19.4326, -99.1332, "Messico"),
        ("Mosca", 55.7558, 37.6173, "Russia"), ("Dubai", 25.2048, 55.2708, "Emirati Arabi"),
        ("Singapore", 1.3521, 103.8198, "Singapore"), ("Hong Kong", 22.3193, 114.1694, "Cina"),
        ("Seul", 37.5665, 126.9780, "Corea del Sud"), ("Amsterdam", 52.3676, 4.9041, "Paesi Bassi"),
        ("Vienna", 48.2082, 16.3738, "Austria"), ("Atene", 37.9838, 23.7275, "Grecia"),
        ("Lisbona", 38.7223, -9.1393, "Portogallo"), ("Stoccolma", 59.3293, 18.0686, "Svezia"),
        ("Zurigo", 47.3769, 8.5417, "Svizzera"), ("Bruxelles", 50.8503, 4.3517, "Belgio")
    ]

    cam_id_counter = 1

    # Generazione capillare fino a quota 1300 nodi distribuiti sulle aree urbane
    while len(cameras) < 1300:
        city, base_lat, base_lon, country = random.choice(base_hubs)
        # Offset geografico per distribuire i nodi nei vari quartieri della città
        lat_offset = random.uniform(-0.06, 0.06)
        lon_offset = random.uniform(-0.06, 0.06)
        
        cameras.append({
            "id": f"CAM-GBL-{cam_id_counter:04d}",
            "name": f"{city} - Nodo Sorveglianza #{cam_id_counter}",
            "lat": round(base_lat + lat_offset, 4),
            "lon": round(base_lon + lon_offset, 4),
            "city": city,
            "country": country,
            "stream_info": "Feed Pubblico / Traffico Urbano",
            "url": "https://www.skylinewebcams.com"
        })
        cam_id_counter += 1

    return jsonify(cameras)
    
