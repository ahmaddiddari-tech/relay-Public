from flask import Flask, request
import requests

app = Flask(__name__)

@app.route("/")
def relay():
    target_url = request.args.get("url")
    if not target_url:
        return {"error": "no url provided"}, 400
    try:
        resp = requests.get(target_url, timeout=10)
        return resp.text
    except Exception as e:
        return {"error": str(e)}, 502

@app.route("/test-relay")
def test():
    return {"relay": "connected"}
