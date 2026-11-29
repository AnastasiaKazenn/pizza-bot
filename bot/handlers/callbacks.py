import logging
from typing import Any, Dict
from bot.messenger import AbstractMessenger
from config import CATALOG, OrderStep
from storage.sqlite_storage import OrderRepository

logger = logging.getLogger(__name__)

def process(callback: Dict[str, Any], messenger: AbstractMessenger, repo: OrderRepository) -> None:
    callback_id = callback["id"]
    user_id = callback["from"]["id"]
    chat_id = callback["message"]["chat"]["id"]
    message_id = callback["message"]["message_id"]
    code = callback.get("data")

    messenger.acknowledge_callback(callback_id)
    
    if not code:
        return
        
    messenger.remove_message(chat_id, message_id)

    current_step = repo.get_step(user_id)
    
    if current_step == OrderStep.PIZZA.value and code in CATALOG[OrderStep.PIZZA.value]:
        repo.update_order(user_id, pizza=code, step=OrderStep.SIZE.value)
        kb = {"inline_keyboard": [[{"text": c, "callback_data": c}] for c in CATALOG[OrderStep.SIZE.value]]}
        messenger.send_text(chat_id, "Выберите размер:", kb)

    elif current_step == OrderStep.SIZE.value and code in CATALOG[OrderStep.SIZE.value]:
        repo.update_order(user_id, size=code, step=OrderStep.DRINK.value)
        kb = {"inline_keyboard": [[{"text": c, "callback_data": c}] for c in CATALOG[OrderStep.DRINK.value]]}
        messenger.send_text(chat_id, "Выберите напиток:", kb)

    elif current_step == OrderStep.DRINK.value and code in CATALOG[OrderStep.DRINK.value]:
        repo.update_order(user_id, drink=code, step=OrderStep.DONE.value)
        
        order = repo.get_order(user_id)
        summary = f"{order['pizza']} {order['size']} {order['drink']}"
        
        messenger.send_text(chat_id, summary)
        repo.clear_active_order(user_id)
        
    else:
        messenger.send_text(chat_id, "Сбой сессии. Введите /start")
