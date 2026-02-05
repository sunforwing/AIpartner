import uuid
import datetime

# 简单的模型类，用于 Demo 阶段
class Message:
    def __init__(self, role, content):
        self.role = role
        self.content = content
        self.timestamp = datetime.datetime.now().isoformat()

class Conversation:
    def __init__(self):
        self.id = str(uuid.uuid4())
        self.messages = []
        self.created_at = datetime.datetime.now().isoformat()
