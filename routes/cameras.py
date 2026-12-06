from flask import Blueprint, jsonify

cameras_bp = Blueprint('cameras', __name__)

@cameras_bp.route("/api/cameras")
def get_cameras():
    cameras = [
        {
            "id": "CAM-IT-RM01",
            "name": "Roma - Vista Panoramica",
            "lat": 41.9028,
            "lon": 12.4964,
            "stream_info": "Feed Pubblico Meteo/Turistico (SkylineWebcams)",
            "url": "https://www.skylinewebcams.com/it/webcam/italia/lazio/roma.html"
        },
        {
            "id": "CAM-IT-VE01",
            "name": "Venezia - Canal Grande",
            "lat": 45.4371,
            "lon": 12.3326,
            "stream_info": "Feed Pubblico Laguna",
            "url": "https://www.skylinewebcams.com/it/webcam/italia/veneto/venezia.html"
        },
        {
            "id": "CAM-IT-MI01",
            "name": "Milano - Piazza Duomo",
            "lat": 45.4642,
            "lon": 9.1900,
            "stream_info": "Feed Pubblico Meteo/Turistico",
            "url": "https://www.skylinewebcams.com/it/webcam/italia/lombardia/milano.html"
        },
        {
            "id": "CAM-US-NY01",
            "name": "New York - Times Square",
            "lat": 40.7580,
            "lon": -73.9855,
            "stream_info": "EarthCam Public Live Feed",
            "url": "https://www.earthcam.com/usa/newyork/timessquare/"
        },
        {
            "id": "CAM-UK-LD01",
            "name": "Londra - Abbey Road",
            "lat": 51.5320,
            "lon": -0.1774,
            "stream_info": "EarthCam Public Street Feed",
            "url": "https://www.earthcam.com/world/england/london/abbeyroad/"
        },
        {
            "id": "CAM-JP-TK01",
            "name": "Tokyo - Shibuya Crossing",
            "lat": 35.6595,
            "lon": 139.7004,
            "stream_info": "Live Public Traffic Cam",
            "url": "https://www.earthcam.com/world/japan/tokyo/"
        }
    ]
    return jsonify(cameras)
  
