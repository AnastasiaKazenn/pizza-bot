import logging
from bot.dispatcher import Dispatcher
from bot.long_polling import BotPoller
from bot.telegram_messenger import TelegramClient
from storage.sqlite_storage import OrderRepository

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s"
)

def bootstrap() -> None:
    repo = OrderRepository(db_path="orders.db")
    repo.init_schema()
    
    messenger = TelegramClient()
    dispatcher = Dispatcher(messenger=messenger, repo=repo)
    poller = BotPoller(messenger=messenger, dispatcher=dispatcher)
    
    poller.start()

if __name__ == "__main__":
    bootstrap()
