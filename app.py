import os
from flask import Flask, render_template
from routes.flights import flights_bp
from routes.ships import ships_bp
from routes.cameras import cameras_bp

app = Flask(__name__)

# Registrazione dei moduli separati
app.register_blueprint(flights_bp)
app.register_blueprint(ships_bp)
app.register_blueprint(cameras_bp)

@app.route("/")
def index():
    return render_template("index.html")

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
  
