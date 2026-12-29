"""Убирает материалы ментора из сборки.

По умолчанию собирается версия для ученицы. Полная версия: MENTOR=1 mkdocs serve

Скрывается:
- разделы из MENTOR_SECTIONS целиком
- все сворачиваемые блоки `??? example` (ответы и заметки для ментора)
- всё между строками `<!-- mentor -->` и `<!-- /mentor -->`
"""

import os
import re

from mkdocs.exceptions import PluginError

MENTOR = os.environ.get("MENTOR") == "1"
MENTOR_SECTIONS = ("Подготовка ментора", "Разминка", "Код для ментора", "Что подготовить заранее")
START, END = "<!-- mentor -->", "<!-- /mentor -->"
FENCE = re.compile(r"\s*(`{3,}|~{3,})")


def strip_mentor(text, name):
    out = []
    section = marked = False
    block = None  # отступ скрытого блока ??? example
    fence = None
    for number, line in enumerate(text.split("\n"), 1):
        indent = len(line) - len(line.lstrip(" "))
        stripped = line.strip()

        if block is not None and stripped and indent <= block:
            block = None

        match = FENCE.match(line)
        if fence:
            if match and stripped == fence:
                fence = None
        elif match:
            fence = match[1]
        elif stripped == START:
            if marked:
                raise PluginError(f"{name}:{number}: вложенный {START}")
            marked = True
            continue
        elif stripped == END:
            if not marked:
                raise PluginError(f"{name}:{number}: {END} без начала")
            marked = False
            continue
        elif re.match(r"##? ", line):
            section = line.lstrip("# ").startswith(MENTOR_SECTIONS)
        elif block is None and re.match(r"\?\?\?\+? example\b", stripped):
            block = indent

        if not (section or marked or block is not None):
            out.append(line)
    if marked:
        raise PluginError(f"{name}: не закрыт {START}")
    result = re.sub(r"\n{3,}", "\n\n", "\n".join(out))
    if re.search(r"для ментора|подготовка ментора", result, re.IGNORECASE):
        raise PluginError(f"{name}: в версии для ученицы осталась заметка ментора")
    return result


def on_config(config):
    if MENTOR:
        config.site_name += " (для ментора)"
    return config


def on_page_markdown(markdown, page, **kwargs):
    return markdown if MENTOR else strip_mentor(markdown, page.file.src_uri)
