from pathlib import Path

import joblib
import pandas as pd

from flask import Flask, request, jsonify
from flask_cors import CORS


app = Flask(__name__)

app.config["MAX_CONTENT_LENGTH"] = 16 * 1024

CORS(app, origins=[
    "http://localhost:8080",
    "http://127.0.0.1:8080"
])

BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR / "model" / "booking_model.joblib"

model = joblib.load(MODEL_PATH)

FEATURES = model.feature_names_in_.tolist()

preprocessor = model.named_steps["preprocessor"]

encoder = preprocessor.named_transformers_["cat"]

categorical_features = next(
    columns
    for name, transformer, columns
    in preprocessor.transformers_
    if name == "cat"
)

CATEGORICAL_FIELDS = {
    field: set(categories.tolist())
    for field, categories
    in zip(categorical_features, encoder.categories_)
}

NUMERIC_FIELDS = [
    field for field in FEATURES
    if field not in CATEGORICAL_FIELDS
]


def validate_booking(data):
    if not isinstance(data, dict):
        raise ValueError("Dados inválidos.")

    for field in FEATURES:
        if field not in data:
            raise ValueError(
                f"Campo obrigatório ausente: {field}"
            )

    for field in NUMERIC_FIELDS:
        value = data[field]

        if type(value) is not int or value < 0:
            raise ValueError(
                f"O campo {field} deve ser um inteiro não negativo."
            )

    for field, categories in CATEGORICAL_FIELDS.items():
        value = data[field]

        if not isinstance(value, str) or value not in categories:
            raise ValueError(
                f"Categoria inválida para o campo {field}."
            )

    if data["is_repeated_guest"] not in (0, 1):
        raise ValueError("Cliente recorrente deve ser 0 ou 1.")

    total_guests = (
        data["adults"]
        + data["children"]
        + data["babies"]
    )

    if total_guests <= 0:
        raise ValueError(
            "A reserva deve possuir pelo menos um hóspede."
        )

    total_nights = (
        data["stays_in_week_nights"]
        + data["stays_in_weekend_nights"]
    )

    if total_nights <= 0:
        raise ValueError(
            "A reserva deve possuir pelo menos uma noite."
        )


@app.route("/health", methods=["GET"])
def health():
    return jsonify({
        "status": "online"
    })


@app.route("/predict", methods=["POST"])
def predict():
    data = request.get_json(silent=True)

    try:
        validate_booking(data)

        booking = pd.DataFrame(
            [data],
            columns=FEATURES
        )

        prediction = int(model.predict(booking)[0])

        return jsonify({
            "prediction": prediction,
            "is_canceled": prediction == 1,
            "message": (
                "Reserva com previsão de cancelamento"
                if prediction == 1
                else "Reserva sem previsão de cancelamento"
            )
        })

    except (ValueError, TypeError, OverflowError) as error:
        return jsonify({
            "error": str(error)
        }), 400


if __name__ == "__main__":
    app.run(port=5000)