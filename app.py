from flask import Flask, request, jsonify
from flask_cors import CORS
import os

app = Flask(__name__)
CORS(app)


@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "message": "EnergyMind AI Backend is running!"
    })


@app.route("/predict", methods=["POST"])
def predict():

    try:
        data = request.get_json()

        month = float(data.get("month", 1))
        temperature = float(data.get("temperature", 30))
        occupants = float(data.get("occupants", 1))
        previous_usage = float(data.get("previous_usage", 100))

        if (
            month < 1 or month > 12
            or temperature < 0
            or occupants < 1
            or previous_usage <= 0
        ):
            return jsonify({
                "error": "Invalid input values"
            }), 400

        predicted_usage = (
            previous_usage * 0.75
            + temperature * 1.5
            + occupants * 8
            + month * 0.5
        )

        return jsonify({
            "predicted_usage": round(predicted_usage, 2),
            "message": "Electricity prediction generated successfully"
        })

    except (TypeError, ValueError):
        return jsonify({
            "error": "Please provide valid numerical inputs"
        }), 400

    except Exception as error:
        return jsonify({
            "error": str(error)
        }), 500


if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=int(os.environ.get("PORT", 5000))
    )