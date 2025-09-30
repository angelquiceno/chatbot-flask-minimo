from flask import Flask, request, jsonify
import requests

app = Flask(__name__)

EXTERNAL_API = "https://api.adviceslip.com/advice"


def fetch_advice() -> str:
    resp = requests.get(EXTERNAL_API, timeout=5)
    resp.raise_for_status()
    data = resp.json()
    return data.get("slip", {}).get("advice", "Sigue aprendiendo cada día.")


@app.get("/health")
def health():
    return jsonify(status="ok")


@app.post("/chat")
def chat():
    payload = request.get_json(silent=True) or {}
    user_msg = (payload.get("message") or "").strip()
    if not user_msg:
        return jsonify(error="message is required"), 400
    try:
        advice = fetch_advice()
    except Exception:
        advice = "No pude obtener consejo externo ahora mismo, pero aquí estoy para ayudarte."
    reply = f"Me dijiste: '{user_msg}'. Consejo: {advice}"
    return jsonify(reply=reply)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)