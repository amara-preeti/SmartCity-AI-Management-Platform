"""Shared platform constants and enumerations."""

ROLES = ["citizen", "officer", "admin", "emergency"]

COMPLAINT_CATEGORIES = [
    "road_infrastructure",
    "water_supply",
    "electricity",
    "waste_management",
    "environment",
    "public_transport",
    "noise_pollution",
    "other",
]

COMPLAINT_STATUSES = [
    "submitted",
    "acknowledged",
    "in_progress",
    "resolved",
    "closed",
    "rejected",
]

INCIDENT_SEVERITIES = ["low", "medium", "high", "critical"]

DEPARTMENTS = [
    {"code": "ROADS", "name": "Roads & Infrastructure"},
    {"code": "WATER", "name": "Water Supply"},
    {"code": "ENERGY", "name": "Electricity & Energy"},
    {"code": "WASTE", "name": "Waste Management"},
    {"code": "ENV", "name": "Environment"},
    {"code": "TRANS", "name": "Public Transport"},
    {"code": "EMRG", "name": "Emergency Services"},
]
