import logging
from typing import Any, Dict, List, Optional
import requests
from requests.exceptions import RequestException
from bot.messenger import AbstractMessenger
from config import TELEGRAM_TOKEN, TELEGRAM_BASE_URL

logger = logging.getLogger(__name__)

class TelegramAPIError(Exception):
    pass

class TelegramClient(AbstractMessenger):
    def __init__(self) -> None:
        self._api_url = f"{TELEGRAM_BASE_URL}/bot{TELEGRAM_TOKEN}"
        self._session = requests.Session()

    def _execute(self, method: str, payload: Dict[str, Any]) -> Dict[str, Any]:
        url = f"{self._api_url}/{method}"
        try:
            response = self._session.post(url, json=payload, timeout=60)
            response.raise_for_status()
            data = response.json()
            if not data.get("ok"):
                logger.error(f"Telegram API error in {method}: {data}")
            return data
        except RequestException as e:
            logger.error(f"Network error calling {method}: {e}")
            if hasattr(e, 'response') and e.response is not None:
                logger.error(f"Response body: {e.response.text}")
            return {"ok": False}

    def send_text(self, chat_id: int, text: str, reply_markup: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        payload = {"chat_id": chat_id, "text": text}
        if reply_markup:
            payload["reply_markup"] = reply_markup
        return self._execute("sendMessage", payload)

    def remove_message(self, chat_id: int, message_id: int) -> Dict[str, Any]:
        return self._execute("deleteMessage", {"chat_id": chat_id, "message_id": message_id})

    def acknowledge_callback(self, callback_query_id: str) -> Dict[str, Any]:
        return self._execute("answerCallbackQuery", {"callback_query_id": callback_query_id})

    def poll_updates(self, offset: int, timeout: int = 30, limit: int = 100) -> List[Dict[str, Any]]:
        payload = {
            "offset": offset,
            "timeout": timeout,
            "limit": limit,
            "allowed_updates": ["message", "callback_query"]
        }
        res = self._execute("getUpdates", payload)
        return res.get("result", [])
