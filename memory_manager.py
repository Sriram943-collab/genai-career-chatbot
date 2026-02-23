from config import Config

class MemoryManager:

    def __init__(self):
        self.chat_history = []

    def add_user_message(self, message):
        self.chat_history.append({
            "role": "user",
            "content": message
        })
        self._trim_history()

    def add_ai_message(self, message):
        self.chat_history.append({
            "role": "assistant",
            "content": message
        })
        self._trim_history()

    def get_history(self):
        return self.chat_history

    def clear_history(self):
        self.chat_history = []

    def _trim_history(self):
        if len(self.chat_history) > Config.MAX_HISTORY_LENGTH * 2:
            self.chat_history = self.chat_history[-Config.MAX_HISTORY_LENGTH * 2:]