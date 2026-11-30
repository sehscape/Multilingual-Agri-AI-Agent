"""Field-work test — "Can I spray / irrigate today?"

  1. The verdicts, on hand-made hourly forecasts: rain now, rain in 3 hours,
     strong wind, a breeze, heat, darkness, calm weather; heavy rain in the
     next day, rain tomorrow, a storm, a frosty night, a hot day, dry weather.
  2. The best time offered, and how it is said in each language.
  3. MET Norway forecasts (the fallback provider) carry the hours too.
  4. The question is recognised in English, Hindi, Punjabi and Marathi — and a
     plain "how much water does wheat need" is not mistaken for it.
  5. "Can I irrigate my wheat today?" is answered from the weather, without
     first asking the crop's age; the card and the answer writer's facts.

Usage (from project root, venv active):
    python scripts/test_field_work.py
"""
import os
import sys
from datetime import datetime, timedelta
from pathlib import Path

os.environ["GROQ_API_KEY"] = ""
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from app.utils.logging import enable_utf8_console
enable_utf8_console()

import logging
logging.disable(logging.WARNING)

from app.agents.clarify import plan_request
from app.agents.understanding import understand_with_rules
from app.tools import field_work as fw
from app.ui.i18n import t

_failures = 0
_total = 0


def check(label: str, ok: bool, detail: str = "") -> None:
    global _failures, _total
    _total += 1
    _failures += 0 if ok else 1
    print(f"[{'PASS' if ok else 'FAIL'}] {label}" + (f"  ({detail})" if detail and not ok else ""))


def forecast(now="2026-11-30T09:20", wind=6.0, temp=26.0, rain=None, gust=None, cold=None,
             current_rain=0.0, code=1, pct=None):
    """An Open-Meteo-shaped forecast: 48 hours from midnight, with rain (mm) at
    the given hour offsets from now, and optional strong wind / cold hours."""
    start = datetime.fromisoformat(now).replace(hour=0, minute=0)
    now_dt = datetime.fromisoformat(now)
    times, rains, winds, temps, codes, pcts = [], [], [], [], [], []
    for h in range(72):
        when = start + timedelta(hours=h)
        ahead = int((when - now_dt.replace(minute=0)).total_seconds() // 3600)
        mm = (rain or {}).get(ahead, 0.0)
        times.append(when.isoformat(timespec="minutes"))
        rains.append(mm)
        winds.append((gust or {}).get(ahead, wind))
        temps.append((cold or {}).get(ahead, temp))
        codes.append(63 if mm >= 1 else code)
        pcts.append(pct)
    return {"current": {"time": now, "temperature_2m": temp, "precipitation": current_rain,
                        "weather_code": 61 if current_rain else code, "wind_speed_10m": wind},
            "hourly": {"time": times, "precipitation": rains, "precipitation_probability": pcts,
                       "wind_speed_10m": winds, "temperature_2m": temps, "weather_code": codes},
            "daily": {}}


def verdict(raw, kind):
    advice = fw.advise(raw, kind)
    return advice[kind]["level"], [code for code, _ in advice[kind]["reasons"]], advice


def main() -> None:
    print("=" * 64 + "\n1. Spraying\n" + "=" * 64)
    level, why, _ = verdict(forecast(current_rain=1.2), "spray")
    check("raining now → don't spray", level == "no" and why[0] == "rain_now", f"{level} {why}")
    level, why, adv = verdict(forecast(rain={3: 2.0}), "spray")
    check("rain in 3 hours → don't spray, and why", level == "no" and why[0] == "rain_at", f"{level} {why}")
    check("…and a dry window after the rain is offered", adv["spray"]["best"] is not None)
    level, why, _ = verdict(forecast(rain={8: 2.0}), "spray")
    check("rain only in 8 hours → spray now", level == "yes", f"{level} {why}")
    level, why, _ = verdict(forecast(pct=80), "spray")
    check("80% chance of rain every hour → don't spray", level == "no", f"{level} {why}")
    level, why, _ = verdict(forecast(wind=22), "spray")
    check("wind 22 km/h → don't spray (drift)", level == "no" and why[0] == "windy", f"{level} {why}")
    level, why, _ = verdict(forecast(wind=12), "spray")
    check("wind 12 km/h → spray with care", level == "caution" and why[0] == "breezy", f"{level} {why}")
    level, why, adv = verdict(forecast(now="2026-11-30T13:10", temp=37), "spray")
    check("37°C at 1 pm → spray with care, later", level == "caution" and why[0] == "hot", f"{level} {why}")
    level, why, adv = verdict(forecast(now="2026-11-30T21:30"), "spray")
    best = adv["spray"]["best"]
    check("9:30 pm → wait for daylight; best time tomorrow morning",
          level == "caution" and why[0] == "dark" and best and best.date().day == 1 and best.hour == 6,
          f"{level} {why} {best}")
    level, why, _ = verdict(forecast(), "spray")
    check("calm, dry, 26°C at 9 am → good to spray", level == "yes" and why == ["calm"], f"{level} {why}")
    level, why, _ = verdict(forecast(wind=10.4), "spray")
    check("10.4 km/h is shown as 10 → not 'over 10', good to spray", level == "yes", f"{level} {why}")
    _, _, adv = verdict(forecast(now="2026-11-30T11:10", wind=6, rain={1: 1.0}), "spray")
    best = adv["spray"]["best"]
    check("best time prefers the evening (4–6 pm) over midday", best and best.hour == 16, str(best))
    level, why, _ = verdict(forecast(wind=22, gust={h: 22 for h in range(40)}), "spray")
    check("windy all day and night → 'no good time in the next day'", "no_window" in why, str(why))

    print("\n" + "=" * 64 + "\n2. Irrigation\n" + "=" * 64)
    level, why, _ = verdict(forecast(rain={5: 8.0, 9: 6.0}), "irrigate")
    check("14 mm in the next 24 h → skip", level == "no" and why[0] == "rain_mm", f"{level} {why}")
    level, why, _ = verdict(forecast(rain={26: 9.0, 28: 6.0}), "irrigate")
    check("15 mm tomorrow → better to wait", level == "caution" and why[0] == "rain_tomorrow",
          f"{level} {why}")
    level, why, _ = verdict(forecast(gust={4: 42}), "irrigate")
    check("42 km/h wind this afternoon → wait (lodging)", level == "caution" and why[0] == "storm",
          f"{level} {why}")
    level, why, adv = verdict(forecast(cold={20: 3.0}), "irrigate")
    check("3°C tonight → light evening irrigation against frost",
          level == "yes" and why[0] == "frost" and adv["irrigate"]["best"].hour == 17, f"{level} {why}")
    level, why, _ = verdict(forecast(temp=38), "irrigate")
    check("38°C → irrigate in the evening", level == "yes" and why[0] == "heat", f"{level} {why}")
    level, why, _ = verdict(forecast(), "irrigate")
    check("dry weather → irrigate if the soil is dry", level == "yes" and why == ["dry", "soil_check"],
          f"{level} {why}")
    adv = fw.advise(forecast(now="2026-11-30T18:30"), "irrigate")
    check("at 6:30 pm the best time is now", adv["irrigate"]["best"] == "now")
    check("no hourly forecast → no verdict (no guessing)", fw.advise({"current": {}, "daily": {}}) is None)

    print("\n" + "=" * 64 + "\n3. Times and words in each language\n" + "=" * 64)
    now = datetime(2026, 11, 30, 9, 20)
    cases = [("en", datetime(2026, 11, 30, 17), "5 pm today"), ("en", datetime(2026, 12, 1, 7), "7 am tomorrow"),
             ("hi", datetime(2026, 11, 30, 17), "आज शाम 5 बजे"), ("hi", datetime(2026, 12, 1, 7), "कल सुबह 7 बजे"),
             ("mr", datetime(2026, 12, 1, 14), "उद्या दुपारी 2 वाजता"),
             ("pa", datetime(2026, 11, 30, 21), "ਅੱਜ ਰਾਤ 9 ਵਜੇ"), ("hi", "now", "अभी")]
    for lang, when, want in cases:
        got = fw.say_time(when, now, lang)
        check(f"[{lang}] {want}", got == want, got)
    raw = forecast(rain={3: 2.0})
    advice = fw.advise(raw, "both")
    for lang in ("en", "hi", "pa", "mr"):
        card = fw.card(advice, lang)
        spray = card["items"][0]
        check(f"card [{lang}]: title, verdict and reason in the language",
              card["title"] == t("fw_title", lang) and spray["verdict"] == t("fw_spray_no", lang)
              and "{" not in " ".join(spray["reasons"]) and len(card["items"]) == 2, str(spray))
    facts = fw.english_facts(advice)
    check("answer-writer facts name both verdicts",
          "Spraying: DON'T SPRAY NOW" in facts and "Irrigation:" in facts, facts)

    print("\n" + "=" * 64 + "\n4. MET Norway forecasts carry the hours\n" + "=" * 64)
    from unittest import mock
    from app.tools import weather_tool
    base = datetime(2026, 11, 30, 3, 0)
    series = [{"time": (base + timedelta(hours=h)).strftime("%Y-%m-%dT%H:%M:%SZ"),
               "data": {"instant": {"details": {"air_temperature": 24, "relative_humidity": 60,
                                                "wind_speed": 2.0}},
                        "next_1_hours": {"summary": {"symbol_code": "rain" if h == 4 else "fair_day"},
                                         "details": {"precipitation_amount": 3.0 if h == 4 else 0.0}}}}
              for h in range(30)]
    resp = mock.Mock(status_code=200)
    resp.raise_for_status = lambda: None
    resp.json = lambda: {"properties": {"timeseries": series}}
    with mock.patch.object(weather_tool.requests, "get", return_value=resp):
        met = weather_tool._fetch_met_norway(18.52, 73.86)
    check("MET Norway: hourly series in local time (IST)",
          met["hourly"]["time"][0] == "2026-11-30T08:30" and len(met["hourly"]["time"]) >= 29,
          str(met["hourly"]["time"][:2]))
    level, why, _ = verdict(met, "spray")
    check("MET Norway: rain in 4 hours → don't spray", level == "no" and why[0] == "rain_at",
          f"{level} {why}")

    print("\n" + "=" * 64 + "\n5. The question, in 4 languages\n" + "=" * 64)
    questions = [
        ("Can I spray my cotton today?", "en", "spray"),
        ("Should I irrigate my wheat today?", "en", "irrigate"),
        ("Is it a good time to spray and water the field tomorrow?", "en", "both"),
        ("क्या आज छिड़काव कर सकता हूँ?", "hi", "spray"),
        ("पुणे में कल बारिश होगी क्या? धान की सिंचाई करूं?", "hi", "irrigate"),
        ("ਕੀ ਮੈਂ ਅੱਜ ਲੁਧਿਆਣਾ ਵਿੱਚ ਛਿੜਕਾਅ ਕਰ ਸਕਦਾ ਹਾਂ?", "pa", "spray"),
        ("ਅੱਜ ਕਣਕ ਨੂੰ ਪਾਣੀ ਲਾਵਾਂ?", "pa", "irrigate"),
        ("नाशिकमध्ये आज फवारणी करू शकतो का?", "mr", "spray"),
        ("आज कापसाला पाणी द्यावे का?", "mr", "irrigate"),
        ("How much water does wheat need at 40 days?", "en", None),
        ("माझ्या गव्हाला 300 दिवस झाले, पाणी कधी द्यावे?", "mr", None),
        ("I know my cotton needs water", "en", None),          # "know" is not "now"
    ]
    for text, lang, want in questions:
        u = understand_with_rules(text, lang=lang)
        check(f"[{lang}] {text[:44]} → {want}", u.field_work == want and (not want or u.wants_weather),
              u.summary() + f" field_work={u.field_work}")

    u = understand_with_rules("Should I irrigate my wheat today?", saved_location="Pune", lang="en")
    plan = plan_request(u, "en")
    check("'irrigate my wheat today' → weather + verdict, no age asked",
          plan.run_weather and plan.field_work == "irrigate" and not plan.missing and not plan.reply,
          f"missing={plan.missing} reply={plan.reply}")
    u = understand_with_rules("Can I spray today?", lang="en")
    plan = plan_request(u, "en")
    check("'can I spray today?' with no village → asks for the village",
          plan.reply == t("ask_location", "en") and plan.missing == ["location"], str(plan.reply))
    check("the weather tile tells farmers about it",
          all(t("fw_spray", lang) in t("help_weather", lang) or lang == "en"
              for lang in ("hi", "pa", "mr")) and "spray" in t("help_weather", "en"))

    print("\n" + "=" * 64)
    passed = _total - _failures
    print(f"Result: {passed}/{_total} checks passed — "
          f"{'ALL PASSED' if _failures == 0 else f'{_failures} FAILED'}")
    sys.exit(0 if _failures == 0 else 1)


if __name__ == "__main__":
    main()
