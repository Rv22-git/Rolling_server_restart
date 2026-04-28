import json
import os

class VectorStore:
    def __init__(self, file_path='memory/history.json'):
        self.file_path = file_path
        if not os.path.exists(self.file_path):
            with open(self.file_path, 'w') as f:
                json.dump([], f)

    def add_entry(self, entry):
        with open(self.file_path, 'r') as f:
            data = json.load(f)
        data.append(entry)
        with open(self.file_path, 'w') as f:
            json.dump(data, f, indent=4)

    def get_all(self):
        with open(self.file_path, 'r') as f:
            return json.load(f)

    def search_similar(self, query):
        # Simple dummy similarity search
        all_entries = self.get_all()
        return [e for e in all_entries if query in str(e)]