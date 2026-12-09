"""TF-IDF + LogisticRegression Citizen Complaint Classifier."""
from __future__ import annotations

from typing import Dict, List
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline

TRAINING_SAMPLES = [
    ("Massive water pipe burst in front of house", "water_supply"),
    ("Water leak and broken pipe flooding the street", "water_supply"),
    ("Low tap water pressure and dirty drainage water", "water_supply"),
    ("Sewage overflow near main water pipeline", "water_supply"),
    ("Drinking water contamination and leaking valve", "water_supply"),
    ("Street light not working and sparking electric wire", "electricity"),
    ("Transformer outage causing power cut in ward 5", "electricity"),
    ("Voltage fluctuation and fallen electricity pole", "electricity"),
    ("No power supply electricity blackout in residential block", "electricity"),
    ("Exposed high voltage power cable near school", "electricity"),
    ("Overflowing garbage bin and bad waste smell", "waste_management"),
    ("Missed trash collection and illegal garbage dump", "waste_management"),
    ("Waste bin full needs immediate garbage pickup", "waste_management"),
    ("Rotting waste pile and uncollected trash bags", "waste_management"),
    ("Overflowing dumpster blocking side lane", "waste_management"),
    ("Deep pothole on asphalt road near traffic signal", "road_infrastructure"),
    ("Broken footpath divider and damaged speed breaker", "road_infrastructure"),
    ("Road cave-in blocking two lanes of traffic", "road_infrastructure"),
    ("Huge pothole damaging vehicles on highway", "road_infrastructure"),
    ("Malfunctioning traffic signal at busy intersection", "road_infrastructure"),
    ("Factory smoke air pollution and loud construction noise", "environment"),
    ("Chemical dust and fallen tree blocking park", "environment"),
    ("Excessive noise pollution from industrial generator", "environment"),
    ("Toxic smoke emission and high PM2.5 air pollution", "environment"),
    ("Illegal burning of plastics causing severe smoke", "environment"),
    ("Bus delayed at metro station stop and ticket issue", "public_transport"),
    ("Overcrowded bus route and damaged shelter stop", "public_transport"),
    ("Metro feeder bus missed schedule at central station", "public_transport"),
    ("Public transit bus breakdown and route cancellation", "public_transport"),
    ("Broken ticket machine at bus terminal stop", "public_transport"),
]


class ComplaintClassifier:
    """Supervised NLP classifier for citizen service requests."""

    def __init__(self):
        self._pipeline = Pipeline([
            ("tfidf", TfidfVectorizer(ngram_range=(1, 2), lowercase=True)),
            ("clf", LogisticRegression(C=20.0, max_iter=500, random_state=42)),
        ])
        self._is_trained = False

    def train(self) -> None:
        texts = [t for t, _ in TRAINING_SAMPLES]
        labels = [lbl for _, lbl in TRAINING_SAMPLES]
        self._pipeline.fit(texts, labels)
        self._is_trained = True

    def predict(self, text: str) -> Dict[str, object]:
        if not self._is_trained:
            self.train()
        probs = self._pipeline.predict_proba([text])[0]
        classes = list(self._pipeline.classes_)
        ranked = sorted(zip(classes, probs), key=lambda x: -x[1])
        best_cat, best_prob = ranked[0]
        top_cats: List[Dict[str, object]] = [
            {"category": str(cat), "confidence": round(float(prob), 4)}
            for cat, prob in ranked[:3]
        ]
        return {
            "category": str(best_cat),
            "confidence": round(float(best_prob), 4),
            "top_categories": top_cats,
        }
