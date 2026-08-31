#!/usr/bin/env python3
"""Проверка .ics перед публикацией: структура, кодировка, длина строк, UID.

Использование: python3 tools/validate_ics.py schedule.ics
"""
import sys
from collections import Counter


def check(path):
    errors = []
    raw = open(path, "rb").read()

    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError as e:
        return [f"файл не в UTF-8: {e}"]

    if raw.count(b"\r\n") != raw.count(b"\n"):
        errors.append("не все переводы строк — CRLF (требование RFC 5545)")

    for i, line in enumerate(text.split("\r\n"), 1):
        if len(line.encode("utf-8")) > 75:
            errors.append(f"строка {i}: длиннее 75 октетов, нужна свёртка")

    # развернуть свёрнутые строки
    unfolded = text.replace("\r\n ", "").replace("\r\n\t", "").split("\r\n")

    if unfolded[0] != "BEGIN:VCALENDAR":
        errors.append("первая строка не BEGIN:VCALENDAR")
    if "END:VCALENDAR" not in unfolded:
        errors.append("нет END:VCALENDAR")

    depth = 0
    for line in unfolded:
        if line.startswith("BEGIN:"):
            depth += 1
        elif line.startswith("END:"):
            depth -= 1
        if depth < 0:
            errors.append("несбалансированные BEGIN/END")
            break
    if depth != 0:
        errors.append("несбалансированные BEGIN/END")

    events = sum(1 for line in unfolded if line == "BEGIN:VEVENT")
    uids = [line[4:] for line in unfolded if line.startswith("UID:")]

    # DTSTART считаем только внутри VEVENT — у VTIMEZONE он свой
    starts, in_event = [], False
    for line in unfolded:
        if line == "BEGIN:VEVENT":
            in_event = True
        elif line == "END:VEVENT":
            in_event = False
        elif in_event and line.startswith("DTSTART"):
            starts.append(line)

    if events == 0:
        errors.append("в календаре нет ни одного события")
    if len(uids) != events:
        errors.append(f"UID есть не у всех событий: {len(uids)} UID на {events} событий")
    for uid, n in Counter(uids).items():
        if n > 1:
            errors.append(f"UID повторяется {n} раз: {uid}")
    if len(starts) < events:
        errors.append("не у всех событий есть DTSTART")

    dates = sorted(s.split(":")[-1] for s in starts)
    print(f"{path}: событий {events}, UID уникальных {len(set(uids))}")
    if dates:
        print(f"  период: {dates[0]} — {dates[-1]}")
    return errors


if __name__ == "__main__":
    paths = sys.argv[1:] or ["schedule.ics"]
    failed = False
    for path in paths:
        problems = check(path)
        for p in problems:
            print(f"  ОШИБКА: {p}")
        failed = failed or bool(problems)
    sys.exit(1 if failed else 0)
