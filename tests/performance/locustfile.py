"""Locust load test for SmartCity API endpoints."""
from locust import HttpUser, task, between


class SmartCityAPIUser(HttpUser):
    wait_time = between(1, 3)

    @task(3)
    def check_health(self):
        self.client.get("/api/v1/health")

    @task(2)
    def view_traffic_observations(self):
        self.client.get("/api/v1/traffic/observations")

    @task(2)
    def view_waste_bins(self):
        self.client.get("/api/v1/waste/bins")

    @task(1)
    def view_complaints(self):
        self.client.get("/api/v1/complaints")
