from typing import Any, Dict
from bot.messenger import AbstractMessenger
from bot.handlers import start, callbacks, unknown
from storage.sqlite_storage import OrderRepository

class Dispatcher:
    def __init__(self, messenger: AbstractMessenger, repo: OrderRepository) -> None:
        self.messenger = messenger
        self.repo = repo

    def route(self, update: Dict[str, Any]) -> None:
        if "message" in update:
            self._dispatch_message(update["message"])
        elif "callback_query" in update:
            self._dispatch_callback(update["callback_query"])

    def _dispatch_message(self, message: Dict[str, Any]) -> None:
        text = message.get("text", "")
        if text == "/start":
            start.process(message, self.messenger, self.repo)
        else:
            unknown.process(message, self.messenger)

    def _dispatch_callback(self, callback: Dict[str, Any]) -> None:
        callbacks.process(callback, self.messenger, self.repo)
