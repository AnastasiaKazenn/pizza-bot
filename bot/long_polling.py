import logging
import time
from bot.dispatcher import Dispatcher
from bot.messenger import AbstractMessenger

logger = logging.getLogger(__name__)

class BotPoller:
    def __init__(self, messenger: AbstractMessenger, dispatcher: Dispatcher) -> None:
        self.messenger = messenger
        self.dispatcher = dispatcher
        self._offset = 0

    def start(self) -> None:
        logger.info("Starting polling loop...")
        while True:
            try:
                updates = self.messenger.poll_updates(offset=self._offset)
                for update in updates:
                    self._offset = update["update_id"] + 1
                    self.dispatcher.route(update)
            except Exception as exc:
                logger.exception(f"Unhandled exception in polling loop: {exc}")
                time.sleep(3)
