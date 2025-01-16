from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/check-data", methods=["GET"])
def check_data():
    try:
        with open("/tmp/data.json", "r") as f:
            data = json.load(f)
        return jsonify({"status": "success", "data": data})
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)})

if __name__ == "__main__":
    app.run(debug=True)
