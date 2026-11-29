from typing import Any, Dict
from bot.messenger import AbstractMessenger

def process(message: Dict[str, Any], messenger: AbstractMessenger) -> None:
    chat_id = message["chat"]["id"]
    messenger.send_text(chat_id, "Я вас не понимаю. Пожалуйста, начните заказ с команды /start.")
