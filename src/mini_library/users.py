import uuid

class User:
    def __init__(self, name: str):
        self.name = name
        self.user_id = str(uuid.uuid4())