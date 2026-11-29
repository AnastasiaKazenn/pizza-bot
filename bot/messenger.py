from abc import ABC, abstractmethod
from typing import Any, Dict, List, Optional

class AbstractMessenger(ABC):
    
    @abstractmethod
    def send_text(self, chat_id: int, text: str, reply_markup: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        pass

    @abstractmethod
    def remove_message(self, chat_id: int, message_id: int) -> Dict[str, Any]:
        pass

    @abstractmethod
    def acknowledge_callback(self, callback_query_id: str) -> Dict[str, Any]:
        pass

    @abstractmethod
    def poll_updates(self, offset: int, timeout: int = 30, limit: int = 100) -> List[Dict[str, Any]]:
        pass
