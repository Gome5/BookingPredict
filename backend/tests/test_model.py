from pathlib import Path

import joblib
import pandas as pd
import pytest

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score
)


BASE_DIR = Path(__file__).resolve().parent.parent

MODEL_PATH = BASE_DIR / "model" / "booking_model.joblib"

DATA_PATH = BASE_DIR / "tests" / "test_data.csv"


MIN_ACCURACY = 0.71
MIN_PRECISION = 0.60
MIN_RECALL = 0.72
MIN_F1_SCORE = 0.66


@pytest.fixture(scope="module")
def model():
    return joblib.load(MODEL_PATH)


@pytest.fixture(scope="module")
def predictions(model):
    dataset = pd.read_csv(DATA_PATH)

    X_test = dataset.drop(columns=["is_canceled"])
    y_test = dataset["is_canceled"]

    X_test = X_test[model.feature_names_in_.tolist()]

    y_pred = model.predict(X_test)

    return y_test, y_pred


def test_accuracy(predictions):
    y_test, y_pred = predictions

    accuracy = accuracy_score(y_test, y_pred)

    assert accuracy >= MIN_ACCURACY, (
        f"Acurácia abaixo do mínimo: {accuracy:.4f}"
    )


def test_precision(predictions):
    y_test, y_pred = predictions

    precision = precision_score(
        y_test, y_pred, zero_division=0
    )

    assert precision >= MIN_PRECISION, (
        f"Precisão abaixo do mínimo: {precision:.4f}"
    )


def test_recall(predictions):
    y_test, y_pred = predictions

    recall = recall_score(
        y_test, y_pred, zero_division=0
    )

    assert recall >= MIN_RECALL, (
        f"Recall abaixo do mínimo: {recall:.4f}"
    )


def test_f1_score(predictions):
    y_test, y_pred = predictions

    f1 = f1_score(
        y_test, y_pred, zero_division=0
    )

    assert f1 >= MIN_F1_SCORE, (
        f"F1-score abaixo do mínimo: {f1:.4f}"
    )