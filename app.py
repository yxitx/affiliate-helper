from flask import Flask, jsonify, request
import requests
import os

app = Flask(__name__)

CJ_API_TOKEN = os.getenv("CJ_API_TOKEN")
if not CJ_API_TOKEN:
    raise RuntimeError("请设置环境变量 CJ_API_TOKEN")

HEADERS = {
    "Authorization": CJ_API_TOKEN,
    "Accept": "application/json"
}

@app.route("/cj/commissions", methods=["GET"])
def get_cj_commissions():
    start_date = request.args.get("startDate", "2025-08-01")
    end_date = request.args.get("endDate", "2025-08-07")
    url = "https://commission-detail.api.cj.com/v3/commissions"
    params = {
        "dateType": "event",
        "startDate": start_date,
        "endDate": end_date
    }
    try:
        resp = requests.get(url, headers=HEADERS, params=params, timeout=15)
        resp.raise_for_status()
        return jsonify(resp.json())
    except requests.RequestException as e:
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
