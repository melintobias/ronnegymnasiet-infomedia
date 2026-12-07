from flask import Flask

from router import router

app = Flask(__name__)
app.register_blueprint(router)

# ---- Starta servern ----
if __name__ == "__main__":
    # debug=True startar om servern när du sparar. Använd det bara under utvecklingen.
    app.run(host="0.0.0.0", port=8000, debug=True)
