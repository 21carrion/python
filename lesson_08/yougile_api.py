import requests


class YougileApi:
    def __init__(self, token):
        self.base_url = "https://ru.yougile.com/api-v2"
        self.headers = {
            "Content-Type": "application/json",
            "Authorization": f"Bearer {token}"
        }

    def create_project(self, title):
        url = f"{self.base_url}/projects"
        payload = {"title": title}
        return requests.post(url, headers=self.headers, json=payload)

    def update_project(self, project_id, new_title):
        url = f"{self.base_url}/projects/{project_id}"
        payload = {"title": new_title}
        return requests.put(url, headers=self.headers, json=payload)

    def get_project(self, project_id):
        url = f"{self.base_url}/projects/{project_id}"
        return requests.get(url, headers=self.headers)
