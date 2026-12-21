import pytest
from loguru import logger

from depurate.text.utils import has_emoji, has_pinyin, is_mixed_hanzi


@pytest.mark.parametrize(
    ("text", "mixed"),
    [
        ("国家國家", True),
        ("说", False),
        ("說", False),
        ("你好", False),
        ("Hello", False),
        ("", False),
    ],
)
def test_is_mixed_hanzi(text:str, mixed:bool):
    assert is_mixed_hanzi(text) is mixed


def test_warns_when_text_has_no_hanzi():
    lines = []
    sink = logger.add(lines.append, format="{message}")
    try:
        assert is_mixed_hanzi("Hello") is False
    finally:
        logger.remove(sink)
    assert any("没有识别到中文" in line for line in lines)


@pytest.mark.parametrize(
    ("text", "found"),
    [
        ("今天天气nihao很好", True),
        ("今天天气nǐhǎo很好", True),
        ("今天天气ni3hao3很好", True),
        ("今天天气 ni hao 很好", True),
        ("我ma", True),
        ("xi'an很好", True),
        ("NIHAO很好", True),
        ("nihao", True),
        ("今天天气很好", False),
        ("hello", False),
        ("iPhone很贵", False),
        ("app很好", False),
        ("OK吗", False),
        ("", False),
    ],
)
def test_has_pinyin(text, found):
    assert has_pinyin(text) is found


@pytest.mark.parametrize(
    ("text", "found"),
    [
        ("你好😊", True),
        ("1️⃣", True),
        ("👩‍🚀", True),
        ("🇨🇳", True),
        ("❤️", True),
        ("你好", False),
        ("1", False),
        ("#", False),
        ("", False),
    ],
)
def test_has_emoji(text, found):
    assert has_emoji(text) is found
