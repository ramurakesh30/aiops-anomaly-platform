from locust import HttpUser
from locust import task
from locust import between


class MetricsUser(HttpUser):

    wait_time = between(1, 2)

    @task
    def send_metric(self):

        self.client.post(
            "/metrics", json={"host": "server-1", "cpu": 90, "memory": 60, "disk": 30}
        )
