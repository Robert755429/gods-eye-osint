import os
import time
import requests
from flask import Blueprint, jsonify

cameras_bp = Blueprint('cameras', __name__)

# ---------------------------------------------------------------------------
# Telecamere pubbliche reali tramite Windy Webcams API
# ---------------------------------------------------------------------------
# La vecchia versione generava 1000 puntini a CASO attorno a poche città,
# tutti collegati alla stessa pagina generica della città: non erano
# telecamere vere, solo decorazione.
#
# Qui invece colleghiamo l'app al vero database di webcam pubbliche di Windy
# (70.000+ webcam nel mondo, ciascuna con le sue coordinate precise e il suo
# link diretto). E' gratuito, basta una API key:
#
#   1. Vai su https://api.windy.com/keys e crea una chiave gratuita (free tier)
#   2. Su Render, in "Environment", aggiungi la variabile:
#        WINDY_API_KEY = <la tua chiave>
#   3. Redeploy: ogni puntino sulla mappa sara' una webcam vera, con un link
#      che apre esattamente quella webcam.
#
# Senza chiave impostata, l'endpoint risponde con una lista vuota (niente
# puntini finti) e stampa nei log come procedere.
#
# Nota: il free tier di Windy permette offset fino a 1000 e max 50 risultati
# per chiamata => fino a 1000 webcam reali, che e' esattamente la quantita'
# che l'app mostrava gia'. Il risultato viene tenuto in cache in RAM per non
# fare 20 chiamate ad ogni refresh della pagina (poca RAM, meno richieste).

WINDY_API_KEY = os.environ.get("WINDY_API_KEY")
WINDY_BASE = "https://api.windy.com/webcams/api/v3/webcams"

CACHE_TTL_SECONDS = 1800  # 30 minuti
_cache = {"data": [], "ts": 0}


def _fetch_page(offset, limit=50):
    headers = {"x-windy-api-key": WINDY_API_KEY}
    params = {
        "limit": limit,
        "offset": offset,
        "include": "location,urls,categories",
    }
    r = requests.get(WINDY_BASE, headers=headers, params=params, timeout=8)
    if r.status_code != 200:
        print(f"[cameras] Windy API risposta {r.status_code} all'offset {offset}: {r.text[:200]}")
        return []
    return r.json().get("webcams", [])


def _fetch_all_real_cameras(max_total=1000, page_size=50):
    cameras = []
    offset = 0
    while offset < max_total:
        batch = _fetch_page(offset, page_size)
        if not batch:
            break
        for cam in batch:
            loc = cam.get("location") or {}
            lat, lon = loc.get("latitude"), loc.get("longitude")
            if lat is None or lon is None:
                continue
            urls = cam.get("urls") or {}
            cats = cam.get("categories") or []
            cat_names = ", ".join(c.get("name", "") for c in cats) or "Webcam pubblica"
            cameras.append({
                "id": f"CAM-{cam.get('webcamId')}",
                "name": f"{cam.get('title', 'Webcam')} — {loc.get('city', '')}, {loc.get('country', '')}".strip(", "),
                "lat": lat,
                "lon": lon,
                "city": loc.get("city"),
                "country": loc.get("country"),
                "stream_info": cat_names,
                # Link diretto alla pagina di QUESTA webcam precisa, non a un hub generico
                "url": urls.get("detail") or f"https://www.windy.com/webcams/{cam.get('webcamId')}",
            })
        offset += page_size
    return cameras


@cameras_bp.route("/api/cameras")
def get_cameras():
    if not WINDY_API_KEY:
        print("[cameras] WINDY_API_KEY non impostata: vedi i commenti in routes/cameras.py per attivare le webcam reali.")
        return jsonify([])

    now = time.time()
    if _cache["data"] and (now - _cache["ts"]) < CACHE_TTL_SECONDS:
        return jsonify(_cache["data"])

    try:
        cameras = _fetch_all_real_cameras()
    except Exception as e:
        print(f"[cameras] Errore nel recupero delle webcam reali: {e}")
        cameras = _cache["data"]  # meglio i dati vecchi che niente, se li abbiamo

    if cameras:
        _cache["data"] = cameras
        _cache["ts"] = now

    return jsonify(_cache["data"])
