"""Tests for TF-IDF ComplaintClassifier model and PredictionService integration."""
from models.complaint_classifier import ComplaintClassifier
from inference.prediction_service import PredictionService


def test_tfidf_complaint_classifier_probabilities():
    clf = ComplaintClassifier()
    clf.train()
    res = clf.predict("Huge pothole on main road breaking asphalt")
    assert res["category"] == "road_infrastructure"
    assert res["confidence"] > 0.5
    assert len(res["top_categories"]) == 3


def test_prediction_service_complaint_classification_api_contract():
    svc = PredictionService()
    svc.initialize()
    res = svc.classify_complaint("Massive water pipe burst flooding street")
    assert res["category"] == "water_supply"
    assert res["confidence"] > 0.5
    assert res["top_categories"][0]["category"] == "water_supply"
