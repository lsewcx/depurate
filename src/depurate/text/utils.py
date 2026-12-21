
import re

import emoji
import hanzidentifier
from loguru import logger
from zhon import pinyin

_PINYIN_WORD = re.compile(
    rf"(?<![A-Za-zÀ-ÿüÜ])(?:{pinyin.word})(?![A-Za-zÀ-ÿüÜ])",
    re.I,
)

def is_mixed_hanzi(text:str)->bool:
    if hanzidentifier.identify(text) is hanzidentifier.UNKNOWN:
        logger.warning("没有识别到中文")
        return False
    return hanzidentifier.identify(text) is hanzidentifier.MIXED 
    
def has_pinyin(text: str) -> bool:
    return _PINYIN_WORD.search(text) is not None

def has_emoji(text:str)->bool:
    return emoji.emoji_count(text)>0
