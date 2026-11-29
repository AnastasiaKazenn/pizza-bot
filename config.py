import os
from enum import Enum
from typing import Dict, List

TELEGRAM_TOKEN: str = os.getenv("TELEGRAM_TOKEN", "")
TELEGRAM_BASE_URL: str = os.getenv("TELEGRAM_BASE_URL", "https://api.telegram.org")

class OrderStep(str, Enum):
    PIZZA = "pizza"
    SIZE = "size"
    DRINK = "drink"
    DONE = "done"

CATALOG: Dict[str, List[str]] = {
    OrderStep.PIZZA.value: ["margherita", "pepperoni", "four_cheese", "hawaiian", "napoletano"],
    OrderStep.SIZE.value: ["small", "medium", "large"],
    OrderStep.DRINK.value: ["juice", "mors", "tea", "cola", "none"]
}
