"""Can I spray / irrigate today? — a clear verdict from the hourly forecast.

The rules are the ones agromet advisories (IMD, KVKs) give farmers:

Spraying
  • not while it rains, nor when rain is due within 6 hours — it washes the
    spray off before it works
  • not in wind above 15 km/h (the spray drifts onto the next field and onto
    people); between 10 and 15 km/h only with the nozzle low
  • not in the heat of the day (35 °C and above) — the droplets dry before
    they work — and not in the dark; the morning and evening are best
Irrigation
  • skip it when 10 mm or more of rain is due in the next 24 hours, and wait
    when that much is due tomorrow
  • hold off before strong wind or a storm (30 km/h and above): wet soil and
    wind flatten tall crops
  • on a near-frost night (4 °C or below) a light evening irrigation protects
    the crop
  • otherwise water if the soil is dry, in the evening or early morning

`advise()` returns plain data (levels, reason codes, times), `card()` turns it
into the farmer's language for the web app, and `english_facts()` into the
lines the answer writer is given.
"""
from __future__ import annotations

from datetime import datetime, timedelta
from typing import Optional

from app import locales

KINDS = ("spray", "irrigate")
_RAIN_CODES = {51, 53, 55, 56, 57, 61, 63, 65, 66, 67, 80, 81, 82, 95, 96, 99}
_STORM_CODES = {95, 96, 99}

SPRAY_DRY_HOURS = 6        # rain-free hours a spray needs after it goes on
WET_MM, WET_PCT = 0.5, 50  # an hour counts as rainy from this much (or this likely)
WIND_MAX, WIND_CARE = 15, 10
HOT = 35
IRRIGATE_SKIP_MM = 10
STORM_WIND = 30
FROST = 4


def _num(value) -> Optional[float]:
    try:
        return None if value is None else float(value)
    except (TypeError, ValueError):
        return None


def _hours(raw: dict) -> tuple[Optional[datetime], list[dict]]:
    """The forecast hour by hour from the current hour on (local time)."""
    hourly = raw.get("hourly") or {}
    times = hourly.get("time") or []
    if not times:
        return None, []
    try:
        now = datetime.fromisoformat(str((raw.get("current") or {}).get("time") or times[0]))
    except ValueError:
        now = datetime.fromisoformat(times[0])
    start = now.replace(minute=0, second=0, microsecond=0)

    def col(key, i):
        values = hourly.get(key) or []
        return values[i] if i < len(values) else None

    hours = []
    for i, stamp in enumerate(times):
        when = datetime.fromisoformat(stamp)
        if when < start:
            continue
        hours.append({"when": when, "rain": _num(col("precipitation", i)) or 0.0,
                      "pct": _num(col("precipitation_probability", i)),
                      "wind": _num(col("wind_speed_10m", i)) or 0.0,
                      "temp": _num(col("temperature_2m", i)),
                      "code": col("weather_code", i)})
    return now, hours


def _rainy(hour: dict) -> bool:
    return (hour["rain"] >= WET_MM or (hour["pct"] or 0) >= WET_PCT
            or hour["code"] in _RAIN_CODES and hour["rain"] > 0)


def _spray_window(hours: list[dict]) -> Optional[datetime]:
    """The first calm, cool hour with 6 dry hours after it — in the morning
    (6–10) or evening (4–6 pm) if there is one, else any daylight hour."""
    def good(i: int, hour: dict, clock) -> bool:
        after = hours[i:i + SPRAY_DRY_HOURS]
        return (hour["when"].hour in clock and len(after) == SPRAY_DRY_HOURS
                and not any(_rainy(h) for h in after) and round(hour["wind"]) <= WIND_CARE
                and (hour["temp"] is None or hour["temp"] <= 32))

    for clock in ({6, 7, 8, 9, 10, 16, 17, 18}, set(range(6, 19))):
        hit = next((h["when"] for i, h in enumerate(hours[:30]) if good(i, h, clock)), None)
        if hit:
            return hit
    return None


def _spray(now: datetime, hours: list[dict], cur: dict) -> dict:
    # Compare the wind as it is shown to the farmer ("10 km/h" is not over 10).
    wind = round(_num(cur.get("wind_speed_10m")) or (hours[0]["wind"] if hours else 0.0))
    temp = _num(cur.get("temperature_2m"))
    raining = (_num(cur.get("precipitation")) or 0) >= 0.2 or cur.get("weather_code") in _RAIN_CODES
    wet = next((h for h in hours[:SPRAY_DRY_HOURS] if _rainy(h)), None)
    if raining:
        level, reasons = "no", [("rain_now", {})]
    elif wet:
        level, reasons = "no", [("rain_at", {"time": wet["when"]})]
    elif wind > WIND_MAX:
        level, reasons = "no", [("windy", {"wind": round(wind)})]
    elif not 6 <= now.hour <= 18:
        level, reasons = "caution", [("dark", {})]
    elif temp is not None and temp >= HOT:
        level, reasons = "caution", [("hot", {"temp": round(temp)})]
    elif wind > WIND_CARE:
        level, reasons = "caution", [("breezy", {"wind": round(wind)})]
    else:
        level, reasons = "yes", [("calm", {})]
    best = None if level == "yes" else _spray_window(hours)
    if level != "yes" and best is None:
        reasons.append(("no_window", {}))
    return {"level": level, "reasons": reasons, "best": best}


def _irrigate(now: datetime, hours: list[dict], cur: dict) -> dict:
    next24 = hours[:24]
    rain24 = sum(h["rain"] for h in next24)
    tomorrow = now.date() + timedelta(days=1)
    rain_tomorrow = sum(h["rain"] for h in hours if h["when"].date() == tomorrow)
    gust = max((h["wind"] for h in hours[:12]), default=0.0)
    storm = gust >= STORM_WIND or any(h["code"] in _STORM_CODES for h in hours[:12])
    temps = [h["temp"] for h in next24 if h["temp"] is not None]
    coldest, hottest = (min(temps), max(temps)) if temps else (None, None)

    if (_num(cur.get("precipitation")) or 0) >= 2 or rain24 >= IRRIGATE_SKIP_MM:
        return {"level": "no", "reasons": [("rain_mm", {"mm": round(max(rain24, 1))})],
                "best": None}
    if rain_tomorrow >= IRRIGATE_SKIP_MM:
        return {"level": "caution", "reasons": [("rain_tomorrow", {"mm": round(rain_tomorrow)})],
                "best": None}
    if storm:
        return {"level": "caution", "reasons": [("storm", {"wind": round(max(gust, STORM_WIND))})],
                "best": None}
    if coldest is not None and coldest <= FROST:
        reasons = [("frost", {"temp": round(coldest)})]
    elif hottest is not None and hottest >= HOT:
        reasons = [("heat", {"temp": round(hottest)})]
    else:
        reasons = [("dry", {})]
    reasons.append(("soil_check", {}))
    # Evening is best (less water lost to the sun); before dawn the next best.
    if now.hour < 17:
        best = now.replace(hour=17, minute=0)
    elif now.hour < 21:
        best = "now"
    else:
        best = (now + timedelta(days=1)).replace(hour=6, minute=0)
    return {"level": "yes", "reasons": reasons, "best": best}


def advise(raw: Optional[dict], kind: str = "both") -> Optional[dict]:
    """{"now": datetime, "spray": {...}, "irrigate": {...}} for the kinds asked
    ("spray", "irrigate" or "both"), or None without an hourly forecast."""
    now, hours = _hours(raw or {})
    if now is None or not hours:
        return None
    cur = (raw or {}).get("current") or {}
    out = {"now": now}
    if kind in ("spray", "both"):
        out["spray"] = _spray(now, hours, cur)
    if kind in ("irrigate", "both"):
        out["irrigate"] = _irrigate(now, hours, cur)
    return out


# ── Words ─────────────────────────────────────────────────────────────────────

# Parts of the day, and how a clock time is said, in each language.
_DAY_PARTS = {  # (until hour, word)
    "hi": ((4, "रात"), (11, "सुबह"), (15, "दोपहर"), (19, "शाम"), (24, "रात")),
    "mr": ((4, "रात्री"), (11, "सकाळी"), (15, "दुपारी"), (19, "संध्याकाळी"), (24, "रात्री")),
    "pa": ((4, "ਰਾਤ"), (11, "ਸਵੇਰੇ"), (15, "ਦੁਪਹਿਰ"), (19, "ਸ਼ਾਮ"), (24, "ਰਾਤ")),
    **{code: loc["day_parts"] for code, loc in locales.extra().items()},
}
_DAYS = {"en": ("today", "tomorrow"), "hi": ("आज", "कल"), "mr": ("आज", "उद्या"),
         "pa": ("ਅੱਜ", "ਕੱਲ੍ਹ"),
         **{code: loc["days"] for code, loc in locales.extra().items()}}
_O_CLOCK = {"hi": "बजे", "mr": "वाजता", "pa": "ਵਜੇ",
            **{code: loc["o_clock"] for code, loc in locales.extra().items()}}


def say_time(when, now: datetime, lang: str) -> str:
    """'5 pm today' · 'आज शाम 5 बजे' · 'उद्या सकाळी 7 वाजता' · 'ਕੱਲ੍ਹ ਸਵੇਰੇ 7 ਵਜੇ'."""
    from app.ui.i18n import t
    if when == "now" or not isinstance(when, datetime):
        return t("fw_now", lang)
    day = _DAYS.get(lang, _DAYS["en"])[0 if when.date() == now.date() else 1]
    clock = when.hour % 12 or 12
    if lang not in _DAY_PARTS:
        return f"{clock} {'am' if when.hour < 12 else 'pm'} {day}"
    part = next(word for until, word in _DAY_PARTS[lang] if when.hour < until)
    return f"{day} {part} {clock} {_O_CLOCK[lang]}"


def _lines(item: dict, kind: str, now: datetime, lang: str) -> tuple[str, list[str], Optional[str]]:
    from app.ui.i18n import t
    verdict = t(f"fw_{kind}_{item['level']}", lang)
    reasons = []
    for code, params in item["reasons"]:
        params = {k: say_time(v, now, lang) if k == "time" else v for k, v in params.items()}
        reasons.append(t(f"fw_{code}", lang, **params) if params else t(f"fw_{code}", lang))
    best = t(f"fw_best_{kind}", lang, time=say_time(item["best"], now, lang)) if item["best"] else None
    return verdict, reasons, best


def card(advice: Optional[dict], lang: str) -> Optional[dict]:
    """The verdicts in the farmer's language, for the web app's field-work card."""
    from app.ui.i18n import t
    if not advice:
        return None
    items = []
    for kind in KINDS:
        if kind in advice:
            verdict, reasons, best = _lines(advice[kind], kind, advice["now"], lang)
            items.append({"kind": kind, "level": advice[kind]["level"], "title": t(f"fw_{kind}", lang),
                          "verdict": verdict, "reasons": reasons, "best": best})
    return {"title": t("fw_title", lang), "items": items}


def english_facts(advice: Optional[dict]) -> str:
    """The verdicts as lines for the answer writer (and the offline answer)."""
    if not advice:
        return ""
    lines = [f"Field work today (from the hourly forecast, local time "
             f"{advice['now'].strftime('%H:%M')}):"]
    for kind in KINDS:
        if kind in advice:
            verdict, reasons, best = _lines(advice[kind], kind, advice["now"], "en")
            title = "Spraying" if kind == "spray" else "Irrigation"
            lines.append(f"  • {title}: {verdict.upper()}. " + " ".join(reasons)
                         + (f" {best}" if best else ""))
    return "\n".join(lines)
