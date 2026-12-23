import re

import emoji
import hanzidentifier
from loguru import logger
from zhon import pinyin

_PINYIN_WORD = re.compile(
    rf"(?<![A-Za-zÀ-ÿüÜ0-9])(?:{pinyin.word})(?![A-Za-zÀ-ÿüÜ0-9])",
    re.I,
)


def is_mixed_hanzi(text: str) -> bool:
    hanzi_type = hanzidentifier.identify(text)
    if hanzi_type is hanzidentifier.UNKNOWN:
        logger.warning("没有识别到中文")
        return False
    return hanzi_type is hanzidentifier.MIXED


def has_pinyin(text: str) -> bool:
    return _PINYIN_WORD.search(text) is not None


def has_emoji(text: str) -> bool:
    return emoji.emoji_count(text) > 0
