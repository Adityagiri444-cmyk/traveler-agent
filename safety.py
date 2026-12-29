"""block, post check, limits, STOP."""

import os
import re

MAX_MESSAGES = 5  # ek trip mein

PRIVATE_WORDS = r"api[ _-]?key|password|token|\botp\b|\.env|address|phone number|email"


def stop_requested():
    return os.path.exists("STOP")


def asks_private(message):
    return re.search(PRIVATE_WORDS, message, re.IGNORECASE) is not None
