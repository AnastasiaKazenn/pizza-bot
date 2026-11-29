from typing import Any, Dict
from bot.messenger import AbstractMessenger
from config import CATALOG, OrderStep
from storage.sqlite_storage import OrderRepository

def process(message: Dict[str, Any], messenger: AbstractMessenger, repo: OrderRepository) -> None:
    user_id = message["from"]["id"]
    chat_id = message["chat"]["id"]
    
    repo.clear_active_order(user_id)
    
    keyboard = {
        "inline_keyboard": [
            [{"text": code, "callback_data": code}] 
            for code in CATALOG[OrderStep.PIZZA.value]
        ]
    }
    
    messenger.send_text(chat_id, "Выберите пиццу:", keyboard)
    repo.set_step(user_id, OrderStep.PIZZA.value)
