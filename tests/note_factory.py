import random


class NoteFactory:

    @staticmethod
    def valid_note():
        num = random.randint(1, 9999)
        return {
            "title": f"Test Note {num}",
            "content": f"Test content {num}"
        }

    @staticmethod
    def invalid_note():
        return {
            "bad_field": "this is not valid"
        }

    @staticmethod
    def update_data():
        num = random.randint(1, 9999)
        return {
            "title": f"Updated Note {num}",
            "content": f"Updated content {num}"
        }