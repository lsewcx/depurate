from collections.abc import Iterator

import pytest
from loguru import logger

from depurate.text.utils import has_emoji, has_pinyin, is_mixed_hanzi


@pytest.fixture
def log_lines() -> Iterator[list[str]]:
    lines = []
    sink = logger.add(lines.append, format="{message}")
    try:
        yield lines
    finally:
        logger.remove(sink)


@pytest.mark.parametrize(
    ("text", "mixed"),
    [
        ("国家國家", True),
        ("汉漢", True),
        ("中国 and 中國", True),
        ("说", False),
        ("說", False),
        ("你好", False),
        ("你好，世界！", False),
        ("中国ABC123", False),
        ("中國ABC123", False),
        ("Hello", False),
        ("123😊", False),
        ("", False),
    ],
)
def test_is_mixed_hanzi(text: str, mixed: bool):
    assert is_mixed_hanzi(text) is mixed


@pytest.mark.parametrize("text", ["", "Hello", "123", "😊"])
def test_warns_when_text_has_no_hanzi(text: str, log_lines: list[str]):
    assert is_mixed_hanzi(text) is False
    assert sum("没有识别到中文" in line for line in log_lines) == 1


@pytest.mark.parametrize("text", ["你好", "国家國家"])
def test_does_not_warn_when_text_has_hanzi(text: str, log_lines: list[str]):
    is_mixed_hanzi(text)
    assert not any("没有识别到中文" in line for line in log_lines)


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
        ("māma", True),
        ("NǏ HǍO", True),
        ("ma5", True),
        ("lüè", True),
        ("nv3", True),
        ("nu:3", True),
        ("ni-hao", True),
        ("ni·hao", True),
        ("你好，ma！", True),
        ("今天天气很好", False),
        ("hello", False),
        ("email", False),
        ("social", False),
        ("iPhone很贵", False),
        ("app很好", False),
        ("OK吗", False),
        ("ma6", False),
        ("6ma", False),
        ("123", False),
        ("", False),
    ],
)
def test_has_pinyin(text: str, found: bool):
    assert has_pinyin(text) is found


@pytest.mark.parametrize(
    ("text", "found"),
    [
        ("你好😊", True),
        ("1️⃣", True),
        ("#️⃣", True),
        ("👩‍🚀", True),
        ("👨‍👩‍👧‍👦", True),
        ("🏳️‍🌈", True),
        ("👍🏽", True),
        ("🇨🇳", True),
        ("❤️", True),
        ("©️", True),
        ("☕", True),
        ("😊😊", True),
        ("你好", False),
        ("1", False),
        ("１", False),
        ("#", False),
        ("^_^", False),
        ("   ", False),
        ("", False),
    ],
)
def test_has_emoji(text: str, found: bool):
    assert has_emoji(text) is found
