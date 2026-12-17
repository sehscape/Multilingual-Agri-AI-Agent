"""The nine languages, and what must hold before the app is sold.

  1. Every language file in app/locales/ is complete: each message the app
     uses with the same {placeholders}, every crop, scheme and growth stage,
     and all of it really in that language's script.
  2. Questions in each language reach the right crop, tool, scheme or verdict
     from the words alone (the fallback when the AI service is down).
  3. Messages, times, the schemes checker and the cards speak each language.
  4. An answer is written in the chosen language, and a number that is not in
     the facts never reaches the farmer.
  5. A repeated question does not spend AI quota twice.
  6. Privacy and terms pages, security headers, licensed voice and weather.

No network and no real key: Groq is a scripted fake.

    python scripts/test_languages.py
"""
import base64
import json
import os
import string
import sys
from datetime import datetime
from pathlib import Path
from unittest import mock

os.environ["LITE_MODE"] = "true"
os.environ["GROQ_API_KEY"] = "test-key-not-real"
os.environ["USE_GROQ"] = "true"
for name in ("GOOGLE_TTS_API_KEY", "OPEN_METEO_API_KEY"):
    os.environ[name] = ""
os.environ["BUSINESS_NAME"] = "Test Farms <Pvt>"
os.environ["CONTACT_EMAIL"] = "help@example.com"
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from app.utils.logging import enable_utf8_console  # noqa: E402
enable_utf8_console()
import logging  # noqa: E402
logging.disable(logging.ERROR)

from app import knowledge, locales  # noqa: E402
from app.agents.clarify import plan_request  # noqa: E402
from app.agents.number_check import unsupported, without_unsupported  # noqa: E402
from app.agents.reply_writer import write_reply  # noqa: E402
from app.agents.state import AgentState  # noqa: E402
from app.agents.understanding import understand, understand_with_rules  # noqa: E402
from app.models.agri_glossary import stage_name  # noqa: E402
from app.models.groq_client import GroqClient  # noqa: E402
from app.tools import eligibility, field_work  # noqa: E402
from app.ui.i18n import LANG_CODES, SPOKEN_EXAMPLES, STRINGS, t  # noqa: E402

results = []


def check(label: str, ok, detail: str = "") -> None:
    results.append(bool(ok))
    print(f"[{'PASS' if ok else 'FAIL'}] {label}" + (f"  ({str(detail)[:300]})" if detail and not ok else ""))


def fields(text: str) -> set:
    return {f for _, f, _, _ in string.Formatter().parse(text) if f}


# Shown only on the classic screen, which stays in the first four languages.
CLASSIC_ONLY = {
    "lang_picker", "hero_title", "hero_body_full", "hero_body_lite", "eyebrow_speak", "mic_note",
    "eyebrow_or_type", "eyebrow_question", "lite_note", "text_placeholder", "location_placeholder",
    "ask_button", "pending", "eyebrow_response", "answer_note", "answer_placeholder", "audio_label",
    "eyebrow_say_aloud", "tools_idle", "tools_used", "tools_none", "chip_used", "chip_idle",
    "heard_placeholder", "english_placeholder", "intent_label", "trace_label", "footer_left",
    "err_no_input_lite", "err_type_english", "err_type_english_lite", "mic_note_auto",
    "eyebrow_or_type_any", "text_placeholder_native", "location_note_voice", "eyebrow_can_help",
}

# (question, language, crop, wants weather, scheme, field work)
QUESTIONS = [
    ("આજે કપાસમાં દવાનો છંટકાવ કરું?", "gu", "cotton", True, None, "spray"),
    ("મારી મગફળી 40 દિવસની છે, કયું ખાતર આપું?", "gu", "groundnut", False, None, None),
    ("મગમાં જીવાત આવી છે", "gu", "moong", False, None, None),
    ("સોલાર પંપ યોજના શું છે?", "gu", None, False, "pm_kusum", None),
    ("আমার ধান 40 দিনের, কোন সার দেব?", "bn", "rice", False, None, None),
    ("আজ আলুতে সেচ দেব?", "bn", "potato", True, None, "irrigate"),
    ("কাল বৃষ্টি হবে?", "bn", None, True, None, None),
    ("কিষান ক্রেডিট কার্ড কীভাবে পাব?", "bn", None, False, "kcc", None),
    ("என் நெல் பயிருக்கு 40 நாட்கள் ஆகிறது, என்ன உரம்?", "ta", "rice", False, None, None),
    ("மக்காச்சோளத்தில் புழு தாக்குதல்", "ta", "maize", False, None, None),
    ("இன்று வாழைக்கு மருந்து தெளிக்கலாமா?", "ta", "banana", True, None, "spray"),
    ("பயிர் காப்பீடு திட்டம் பற்றி சொல்லுங்கள்", "ta", None, False, "pmfby", None),
    ("నా వరికి 40 రోజులు, ఏ ఎరువు వేయాలి?", "te", "rice", False, None, None),
    ("వేరుశనగలో తెగులు వచ్చింది", "te", "groundnut", False, None, None),
    ("ఈరోజు మిరపకు పిచికారీ చేయవచ్చా?", "te", "chilli", True, None, "spray"),
    ("రేపు వర్షం పడుతుందా?", "te", None, True, None, None),
    ("ನನ್ನ ಭತ್ತಕ್ಕೆ 40 ದಿನ ಆಗಿದೆ, ಯಾವ ಗೊಬ್ಬರ?", "kn", "rice", False, None, None),
    ("ಹತ್ತಿಗೆ ಕೀಟ ಬಂದಿದೆ", "kn", "cotton", False, None, None),
    ("ಹತ್ತಿರದ ಊರಿನಲ್ಲಿ ಮಳೆ ಬರುತ್ತಾ?", "kn", None, True, None, None),          # ಹತ್ತಿರ (near) is not ಹತ್ತಿ
    ("ಇಂದು ಜೋಳಕ್ಕೆ ನೀರು ಹಾಯಿಸಲೇ?", "kn", "jowar", True, None, "irrigate"),
    ("ಹನಿ ನೀರಾವರಿ ಸಬ್ಸಿಡಿ ಹೇಗೆ ಸಿಗುತ್ತದೆ?", "kn", None, False, "pmksy", None),
]


class FakeLLM:
    """Replies in order; remembers what it was asked."""
    last_model = "fake"

    def __init__(self, *replies):
        self.replies, self.calls = list(replies), 0

    def chat(self, messages, **_):
        self.calls += 1
        return self.replies.pop(0)


def main() -> int:
    extra = locales.extra()
    check("nine languages are offered", len(LANG_CODES) == 9 and set(extra) == {"bn", "te", "ta", "gu", "kn"}, LANG_CODES)

    print("\n== 1. Language files")
    crops, schemes = set(knowledge.crops()), set(knowledge.schemes())
    with_stages = {s["name"] for c in knowledge.crops().values() for s in c["stages"]}
    needed = set(STRINGS) - CLASSIC_ONLY
    for code, loc in extra.items():
        have = set(loc["strings"])
        check(f"[{code}] every message", needed <= have and have <= set(STRINGS),
              f"missing={needed - have} unknown={have - set(STRINGS)}")
        bad = [k for k, v in loc["strings"].items() if "{count}" not in v and k not in ("ask_unsupported_crop", "ask_scheme_unknown")
               and fields(v) != fields(STRINGS[k]["en"])]
        check(f"[{code}] same placeholders", not bad, bad)
        check(f"[{code}] 18 crops, 10 schemes", set(loc["crops"]) == crops and set(loc["schemes"]) == schemes)
        check(f"[{code}] every growth stage", all(stage_name(s, code) for s in with_stages),
              [s for s in with_stages if not stage_name(s, code)])
        lo, hi = loc["range"]
        texts = {**loc["strings"], **loc["stages"], **{k: v[0] for k, v in loc["crops"].items()},
                 **{f"s:{k}": v[0] for k, v in loc["schemes"].items()}}
        foreign = [k for k, v in texts.items() if any(0x0900 <= ord(c) <= 0x0D7F and not lo <= ord(c) <= hi
                                                       and c not in "।॥" for c in v) or not any(lo <= ord(c) <= hi for c in v)]
        check(f"[{code}] all of it in {loc['script']} script", not foreign, foreign)
        words = [w.lower() for ws in loc["crops"].values() for w in ws]
        check(f"[{code}] no two crops share a word", len(words) == len(set(words)))

    print("\n== 2. Questions, from the words alone")
    for text, lang, crop, weather, scheme, work in QUESTIONS:
        u = understand_with_rules(text, lang=lang)
        check(f"[{lang}] {text[:44]}", u.crop == crop and u.wants_weather == weather
              and (u.scheme if u.wants_scheme else None) == scheme and u.field_work == work, u.summary() + f" work={u.field_work}")
    for lang, loc in extra.items():
        u = understand_with_rules(loc["examples"][0], lang=lang)
        check(f"[{lang}] sample question: crop and 40 days understood", u.crop and u.crop_age_days == 40, u.summary())
        u = understand_with_rules(loc["strings"]["el_title"], lang=lang)
        check(f"[{lang}] 'which schemes can I get?' opens the checker", plan_request(u, lang).offer == "eligibility", u.summary())

    # What Whisper really wrote for a spoken "40 days", and the crop or scheme beside it
    for text, lang, days in [("আমার ধান চল্লিষ দিনের কন শার দেবো?", "bn", 40), ("నా వరి పంటకు నలభయ రోజులు", "te", 40),
                             ("મારો કપાસ ચારીસ દિવસનો છે", "gu", 40), ("ನನ್ನ ಭತ್ತಕ್ಕಿ ನಲವತ್ತು ದಿನಾಗಿದೆ", "kn", 40),
                             ("నా వరికి నలభై ఎనిమిది రోజులు", "te", None), ("எத்தனை நாட்கள் ஆகும்", "ta", None)]:
        got = understand_with_rules(text, lang=lang).crop_age_days
        check(f"[{lang}] misheard age: {text[:36]} → {days}", got == days, got)

    def reading(text, lang, **said):
        """What is understood when the model misreads the farmer as `said`."""
        answer = json.dumps({"english": f"My crop is {said.get('crop_age_days')} days old", "topic": "farming", **said})
        return understand(text, lang, client=FakeLLM(answer))

    u = reading("என் நெல்பையிறுக்கு நாற்பது நாட்கள்", "ta", crop="groundnut", crop_age_days=48, wants_crop_advice=True)
    check("the farmer's own word beats the model: rice, not groundnut; 40, not 48",
          u.crop == "rice" and u.crop_age_days == 40 and "48" not in u.english, u.summary() + u.english)
    u = reading("నా వరికి నలభై ఎనిమిది రోజులు", "te", crop="rice", crop_age_days=45, wants_crop_advice=True)
    check("an age nobody can confirm is asked back, not guessed", u.crop_age_days is None, u.summary())
    u = reading("பியம் கிசான் திட்டத்திற்கு என்ன ஆவணங்கள்?", "ta", wants_scheme=True, scheme="kcc")
    check("PM-KISAN stays PM-KISAN", u.scheme == "pm_kisan", u.summary())
    u = reading("મારી મગ્ફણી મારી યળ આવી છે", "gu", crop="groundnut", wants_crop_advice=True)
    check("a misheard મગફળી is left to the model, not read as moong", u.crop == "groundnut", u.summary())
    u = reading("मेरी गेहूं दो महीने की है", "hi", crop="wheat", crop_age_days=60, wants_crop_advice=True)
    check("Hindi 'two months' is still 60 days", u.crop_age_days == 60, u.summary())

    print("\n== 3. Messages, times, checker, cards")
    now = datetime(2026, 12, 17, 9, 0)
    for lang, loc in extra.items():
        lo, hi = loc["range"]
        plan = plan_request(understand_with_rules("wheat fertilizer", lang=lang), lang)
        check(f"[{lang}] asks the crop's age, naming the crop", loc["crops"]["wheat"][0] in (plan.reply or ""), plan.reply)
        check(f"[{lang}] help tile filled in", "18" in t("help_crop", lang) and "{" not in t("ask_unsupported_crop", lang, crop="x"))
        said = field_work.say_time(datetime(2026, 12, 18, 17), now, lang)
        check(f"[{lang}] 'tomorrow 5 pm' → {said}", said.startswith(loc["days"][1]) and "5" in said)
        result = eligibility.check({"state": "other", "land": "own", "size": "small", "age": "young", "tax": "no"}, lang)
        blob = " ".join([result["summary"], *result["documents"]] + [r["name"] + r["benefit"] + r["where"] for r in result["schemes"]])
        check(f"[{lang}] schemes checker", result["count"] == 8 and "{" not in blob and loc["land_record"] in blob, result["count"])
        check(f"[{lang}] four sample questions", len(SPOKEN_EXAMPLES[lang]) == 4)

    print("\n== 4. The written answer")
    state = AgentState(source_language="ta", response_language="ta", original_text="உரம்?", english_text="Fertilizer?")
    state.crop_data = {"context": "Apply 25 kg Urea per acre. Rs 6,000. Temperature 28.4°C"}
    good = "ஏக்கருக்கு 25 கிலோ யூரியா போடுங்கள். நன்றாக நீர் பாய்ச்சுங்கள்."
    check("a Tamil answer whose numbers are in the facts passes", write_reply(FakeLLM(good), state, "ta") == good)
    fake = FakeLLM("Use 25 kg of urea now for this crop.", good)
    check("an English answer to a Tamil farmer is asked for again", write_reply(fake, state, "ta") == good and fake.calls == 2)
    fake = FakeLLM(good.replace("25", "50"), good)
    check("a wrong dose (50 for 25) is sent back for correction", write_reply(fake, state, "ta") == good and fake.calls == 2)
    stubborn = "நன்றாக நீர் பாய்ச்சி களை எடுங்கள். ஏக்கருக்கு 50 கிலோ போடுங்கள்."
    out = write_reply(FakeLLM(stubborn, stubborn), state, "ta")
    check("a dose that stays wrong is removed, the rest is kept", "50" not in out and "களை" in out, out)
    try:
        write_reply(FakeLLM("50 கிலோ போடுங்கள்.", "50 கிலோ போடுங்கள்."), state, "ta")
        check("an answer that is only a wrong dose is refused", False)
    except ValueError:
        check("an answer that is only a wrong dose is refused", True)
    facts = "Rs 6,000 in 3 parts. 28.4 degrees. 0.4 g/litre"
    check("6000 = 6,000 = ६०००; 28.4 may be said as 28", not unsupported("6000, ६,०००, 28, 0.4", facts))
    check("0.4 is not 4, and list numbers are not doses", unsupported("1. Use 4 g\n2. Wait", facts) == ["4"])
    check("a decimal never splits a sentence", without_unsupported("Spray 0.4 g. Add 9 g.", facts) == "Spray 0.4 g.")

    print("\n== 5. Answer cache")
    client = GroqClient(api_key="x", models=["m"])
    calls = []
    client._chat_once = lambda *a: calls.append(1) or "answer"
    ask = [{"role": "user", "content": "How do I apply for PM-KISAN?"}]
    client.chat(ask), client.chat(ask)
    check("the same question with the same facts asks Groq once", len(calls) == 1)
    client.chat([{"role": "user", "content": "other facts"}])
    check("different facts → a fresh answer", len(calls) == 2)

    print("\n== 6. Ready to sell")
    from fastapi.testclient import TestClient
    from app.web import server
    web = TestClient(server.create_app(with_classic=False))
    for path in ("/privacy", "/terms"):
        page = web.get(path)
        check(f"{path}: names the operator (escaped) and the contact", page.status_code == 200 and "{{" not in page.text
              and "Test Farms &lt;Pvt&gt;" in page.text and "help@example.com" in page.text)
    home = web.get("/")
    check("security headers on the app", "frame-ancestors 'none'" in home.headers["content-security-policy"]
          and home.headers["x-content-type-options"] == "nosniff" and "microphone=(self)" in home.headers["permissions-policy"])
    check("no inline script for that policy to block", "<script>" not in home.text)
    check("the page loads a font for every script", all(s in home.text for s in ("Bengali", "Telugu", "Tamil", "Gujarati", "Kannada")))
    config = web.get("/api/config").json()
    check("config: nine languages", len(config["languages"]) == 9 and len(config["strings"]["ta"]) == len(STRINGS))
    req = mock.Mock(headers={"cf-connecting-ip": "9.9.9.9", "x-forwarded-for": "1.1.1.1, 2.2.2.2"})
    check("rate limit: a faked X-Forwarded-For does not make a new visitor", server._client(req) == "9.9.9.9")

    from app.models import tts
    reply = mock.Mock(json=lambda: {"audioContent": base64.b64encode(b"mp3!").decode()})
    with mock.patch("requests.post", return_value=reply) as post:
        path = tts.GoogleCloudTTS().generate("வணக்கம்", "ta")
    body = post.call_args.kwargs
    check("licensed voice: Google Cloud, in Tamil, key in a header", Path(path).read_bytes() == b"mp3!"
          and body["json"]["voice"]["languageCode"] == "ta-IN" and "X-Goog-Api-Key" in body["headers"])
    os.remove(path)
    from app.tools import weather_tool
    with mock.patch.object(weather_tool, "_KEY", {"apikey": "k"}), \
            mock.patch.object(weather_tool.requests, "get", side_effect=RuntimeError) as get:
        weather_tool._fetch_forecast(18.5, 73.8)
    check("paid weather key is sent when set", get.call_args.kwargs["params"]["apikey"] == "k")

    passed = sum(results)
    print(f"\nResult: {passed}/{len(results)} checks passed{' — ALL PASSED' if passed == len(results) else ''}")
    return 0 if passed == len(results) else 1


if __name__ == "__main__":
    sys.exit(main())
