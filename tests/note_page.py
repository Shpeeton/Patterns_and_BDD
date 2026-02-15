import requests


class NotePage:
    def __init__(self, base_url="http://127.0.0.1:8000"):
        self.base_url = base_url
        self.notes_url = f"{base_url}/notes"

    def create(self, data):
        """POST /notes"""
        return requests.post(self.notes_url, json=data)

    def get_all(self):
        """GET /notes"""
        return requests.get(self.notes_url)

    def get_one(self, note_id):
        """GET /notes/{id}"""
        return requests.get(f"{self.notes_url}/{note_id}")

    def update(self, note_id, data):
        """PUT /notes/{id}"""
        return requests.put(f"{self.notes_url}/{note_id}", json=data)

    def delete(self, note_id):
        """DELETE /notes/{id}"""
        return requests.delete(f"{self.notes_url}/{note_id}")