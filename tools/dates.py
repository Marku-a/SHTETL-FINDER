#!/usr/bin/env python3
"""Convert Julian or Hebrew dates to the Gregorian calendar."""
import argparse
import datetime as dt

MONTHS = ["nisan", "iyar", "sivan", "tammuz", "av", "elul", "tishrei",
          "cheshvan", "kislev", "tevet", "shevat", "adar", "adar2"]
DAYS = ["mon", "tue", "wed", "thu", "fri", "sat", "sun"]
EPOCH = -1373427  # fixed offset; tests check it against known holiday dates


def julian(text):
    y, m, d = map(int, text.split("-"))
    leap = y % 4 == 0
    days = [31, 29 if leap else 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
    if not (1 <= m <= 12 and 1 <= d <= days[m - 1]):
        raise ValueError(f"no such Julian date: {text}")
    a = (14 - m) // 12
    yy, mm = y + 4800 - a, m + 12 * a - 3
    jdn = d + (153 * mm + 2) // 5 + 365 * yy + yy // 4 - 32083
    return dt.date.fromordinal(jdn - 1721425)


def is_leap(y):
    return (7 * y + 1) % 19 < 7


def _elapsed(y):
    months = (235 * y - 234) // 19
    parts = 12084 + 13753 * months
    day = 29 * months + parts // 25920
    return day + 1 if (3 * (day + 1)) % 7 < 3 else day


def _new_year(y):
    a, b, c = _elapsed(y - 1), _elapsed(y), _elapsed(y + 1)
    return EPOCH + b + (2 if c - b == 356 else 1 if b - a == 382 else 0)


def _month_days(y, m):
    length = _new_year(y + 1) - _new_year(y)
    if m in (2, 4, 6, 10, 13) or (m == 12 and not is_leap(y)):
        return 29
    if m == 8:
        return 30 if length % 10 == 5 else 29
    if m == 9:
        return 29 if length % 10 == 3 else 30
    return 30


def hebrew(y, month, d):
    if not 4000 <= y <= 6999:
        raise ValueError("write the full Hebrew year, such as 5650")
    name = {"adar1": "adar", "heshvan": "cheshvan", "marcheshvan": "cheshvan"}.get(
        month.lower(), month.lower())
    if name not in MONTHS:
        raise ValueError(f"unknown month {month}; use one of {', '.join(MONTHS)}")
    m = MONTHS.index(name) + 1
    if m == 13 and not is_leap(y):
        raise ValueError(f"{y} was not a leap year, so it has a single Adar")
    if not 1 <= d <= _month_days(y, m):
        raise ValueError(f"{month} {y} has {_month_days(y, m)} days")
    last = 13 if is_leap(y) else 12
    before = list(range(7, m)) if m >= 7 else list(range(7, last + 1)) + list(range(1, m))
    return dt.date.fromordinal(_new_year(y) + sum(_month_days(y, k) for k in before) + d - 1)


def every(years, months, days, weekday=None):
    """All the dates that a partly worn Hebrew date can be; combinations that never existed are left out."""
    out = []
    for y in years:
        for m in months:
            for d in days:
                try:
                    g = hebrew(y, m, d)
                except ValueError:
                    if m.lower() not in MONTHS + ["adar1", "heshvan", "marcheshvan"] or not 4000 <= y <= 6999:
                        raise
                    continue
                if weekday in (None, DAYS[g.weekday()]):
                    out.append((y, m, d, g))
    return out


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    s = p.add_subparsers(dest="kind", required=True)
    j = s.add_parser("julian")
    j.add_argument("date", help="YYYY-MM-DD")
    h = s.add_parser("hebrew")
    h.add_argument("year", type=int)
    h.add_argument("month", help=", ".join(MONTHS))
    h.add_argument("day", type=int)
    w = s.add_parser("list", help="every date that a partly worn Hebrew date can be")
    w.add_argument("--year", required=True, help="one or more, such as 5654,5655")
    w.add_argument("--month", required=True, help="one or more, such as sivan,tammuz")
    w.add_argument("--day", required=True, help="one or more, such as 16,17")
    w.add_argument("--weekday", choices=DAYS, help="if the stone names it")
    a = p.parse_args()
    try:
        if a.kind == "julian":
            print(julian(a.date).isoformat(), "Gregorian")
        elif a.kind == "list":
            found = every([int(x) for x in a.year.split(",")], [x.strip() for x in a.month.split(",")],
                          [int(x) for x in a.day.split(",")], a.weekday)
            for y, m, d, g in found:
                print(f"{d} {m} {y} = {g.isoformat()} ({DAYS[g.weekday()]}), from the sunset before")
            if not found:
                print("No such date. One of the letters is probably read wrongly.")
        else:
            g = hebrew(a.year, a.month, a.day)
            if a.month.lower() == "adar" and is_leap(a.year):
                print("Note: a leap year. This is Adar I; use Adar2 for the second Adar.")
            eve = g - dt.timedelta(days=1)
            print(f"{g.isoformat()} Gregorian (from sunset on {eve.isoformat()})")
    except ValueError as e:
        p.error(str(e))
