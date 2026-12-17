"""UI translations — every piece of on-screen text in English, Hindi, Punjabi, Marathi.

The language picked on the page drives the whole interface: labels, buttons,
instructions, placeholders, tool status, error messages and voice prompts.
The farmer's question and the agent's answer are content, not UI; see
app/ui/gradio_app.py for how voice questions in each language are handled.

Keep every key present in all four languages — scripts/test_i18n.py checks it.
"""
from __future__ import annotations

from app import knowledge, locales

# Picker labels — exactly as shown on the page — and their language codes.
# Each language is written in its own script first, so a farmer finds theirs
# at a glance. (Flag emoji were dropped: Windows shows them as "GB" / "IN".)
BASE_CHOICES = [   # written out in this file; the classic screen offers these
    ("English", "en"),
    ("हिंदी Hindi", "hi"),
    ("ਪੰਜਾਬੀ Punjabi", "pa"),
    ("मराठी Marathi", "mr"),
]
# …and the languages that have a file of their own in app/locales/.
LANG_CHOICES = BASE_CHOICES + [(f"{loc['native']} {loc['name']}", code)
                               for code, loc in locales.extra().items()]
BASE_CODES = tuple(code for _, code in BASE_CHOICES)
LANG_CODES = tuple(code for _, code in LANG_CHOICES)
DEFAULT_LANG = "en"

# Language names, written in each UI language: LANG_NAMES[ui_lang][lang].
LANG_NAMES = {
    "en": {"en": "English", "hi": "Hindi", "pa": "Punjabi", "mr": "Marathi"},
    "hi": {"en": "अंग्रेज़ी", "hi": "हिन्दी", "pa": "पंजाबी", "mr": "मराठी"},
    "pa": {"en": "ਅੰਗਰੇਜ਼ੀ", "hi": "ਹਿੰਦੀ", "pa": "ਪੰਜਾਬੀ", "mr": "ਮਰਾਠੀ"},
    "mr": {"en": "इंग्रजी", "hi": "हिंदी", "pa": "पंजाबी", "mr": "मराठी"},
}

STRINGS: dict[str, dict[str, str]] = {
    # ── Header & hero ────────────────────────────────────────────────────────
    "brand": {
        "en": "Agri Assistant", "hi": "कृषि सहायक",
        "pa": "ਖੇਤੀ ਸਹਾਇਕ", "mr": "कृषी सहाय्यक",
    },
    "lang_picker": {"en": "Language", "hi": "भाषा", "pa": "ਭਾਸ਼ਾ", "mr": "भाषा"},
    "hero_eyebrow": {
        "en": "For Indian farmers", "hi": "भारतीय किसानों के लिए",
        "pa": "ਭਾਰਤੀ ਕਿਸਾਨਾਂ ਲਈ", "mr": "भारतीय शेतकऱ्यांसाठी",
    },
    "hero_title": {  # HTML — <em> marks the accented phrase
        "en": "Ask in your<br><em>own language.</em>",
        "hi": "पूछिए<br><em>अपनी भाषा में।</em>",
        "pa": "ਪੁੱਛੋ<br><em>ਆਪਣੀ ਭਾਸ਼ਾ ਵਿੱਚ।</em>",
        "mr": "विचारा<br><em>तुमच्या भाषेत.</em>",
    },
    "hero_body_full": {
        "en": "Ask about your crop, the weather over your field, or a government "
              "scheme — speak in Hindi, Punjabi, Marathi or English, and get "
              "practical advice back.",
        "hi": "अपनी फसल, खेत के मौसम या किसी सरकारी योजना के बारे में पूछिए — "
              "हिन्दी, पंजाबी, मराठी या अंग्रेज़ी में बोलिए, और काम की सलाह पाइए।",
        "pa": "ਆਪਣੀ ਫ਼ਸਲ, ਖੇਤ ਦੇ ਮੌਸਮ ਜਾਂ ਕਿਸੇ ਸਰਕਾਰੀ ਯੋਜਨਾ ਬਾਰੇ ਪੁੱਛੋ — "
              "ਹਿੰਦੀ, ਪੰਜਾਬੀ, ਮਰਾਠੀ ਜਾਂ ਅੰਗਰੇਜ਼ੀ ਵਿੱਚ ਬੋਲੋ, ਅਤੇ ਕੰਮ ਦੀ ਸਲਾਹ ਪਾਓ।",
        "mr": "तुमचे पीक, शेतातील हवामान किंवा एखाद्या सरकारी योजनेबद्दल विचारा — "
              "हिंदी, पंजाबी, मराठी किंवा इंग्रजीत बोला, आणि उपयुक्त सल्ला मिळवा.",
    },
    "hero_body_lite": {
        "en": "Type a question in English about your crop, the weather over your "
              "field, or a government scheme — and get practical advice back.",
        "hi": "अपनी फसल, खेत के मौसम या किसी सरकारी योजना के बारे में अंग्रेज़ी में "
              "सवाल लिखिए — और काम की सलाह पाइए।",
        "pa": "ਆਪਣੀ ਫ਼ਸਲ, ਖੇਤ ਦੇ ਮੌਸਮ ਜਾਂ ਕਿਸੇ ਸਰਕਾਰੀ ਯੋਜਨਾ ਬਾਰੇ ਅੰਗਰੇਜ਼ੀ ਵਿੱਚ "
              "ਸਵਾਲ ਲਿਖੋ — ਅਤੇ ਕੰਮ ਦੀ ਸਲਾਹ ਪਾਓ।",
        "mr": "तुमचे पीक, शेतातील हवामान किंवा एखाद्या सरकारी योजनेबद्दल इंग्रजीत "
              "प्रश्न लिहा — आणि उपयुक्त सल्ला मिळवा.",
    },

    # ── Ask panel ────────────────────────────────────────────────────────────
    "eyebrow_speak": {"en": "Speak", "hi": "बोलिए", "pa": "ਬੋਲੋ", "mr": "बोला"},
    "mic_note": {  # {language} = the chosen language's name
        "en": "Tap the microphone and ask in {language}.",
        "hi": "माइक दबाइए और {language} में पूछिए।",
        "pa": "ਮਾਈਕ ਦਬਾਓ ਅਤੇ {language} ਵਿੱਚ ਪੁੱਛੋ।",
        "mr": "माइक दाबा आणि {language}मध्ये विचारा.",
    },
    "eyebrow_or_type": {
        "en": "Or type", "hi": "या लिखिए (अंग्रेज़ी में)",
        "pa": "ਜਾਂ ਲਿਖੋ (ਅੰਗਰੇਜ਼ੀ ਵਿੱਚ)", "mr": "किंवा लिहा (इंग्रजीत)",
    },
    "eyebrow_question": {
        "en": "Your question", "hi": "आपका सवाल (अंग्रेज़ी में)",
        "pa": "ਤੁਹਾਡਾ ਸਵਾਲ (ਅੰਗਰੇਜ਼ੀ ਵਿੱਚ)", "mr": "तुमचा प्रश्न (इंग्रजीत)",
    },
    "lite_note": {
        "en": "Voice questions run in the full version. This lightweight demo takes "
              "typed questions in English.",
        "hi": "आवाज़ से सवाल पूरे संस्करण में पूछे जा सकते हैं। इस हल्के डेमो में "
              "सवाल अंग्रेज़ी में लिखकर पूछिए।",
        "pa": "ਆਵਾਜ਼ ਨਾਲ ਸਵਾਲ ਪੂਰੇ ਸੰਸਕਰਣ ਵਿੱਚ ਪੁੱਛੇ ਜਾ ਸਕਦੇ ਹਨ। ਇਸ ਹਲਕੇ ਡੈਮੋ ਵਿੱਚ "
              "ਸਵਾਲ ਅੰਗਰੇਜ਼ੀ ਵਿੱਚ ਲਿਖ ਕੇ ਪੁੱਛੋ।",
        "mr": "आवाजाने प्रश्न पूर्ण आवृत्तीत विचारता येतात. या हलक्या डेमोमध्ये "
              "प्रश्न इंग्रजीत लिहून विचारा.",
    },
    "text_placeholder": {
        "en": "Will it rain in Pune tomorrow? Any scheme for irrigation?",
        "hi": "अंग्रेज़ी में लिखें, जैसे: Will it rain in Pune tomorrow?",
        "pa": "ਅੰਗਰੇਜ਼ੀ ਵਿੱਚ ਲਿਖੋ, ਜਿਵੇਂ: Will it rain in Pune tomorrow?",
        "mr": "इंग्रजीत लिहा, उदा.: Will it rain in Pune tomorrow?",
    },
    "eyebrow_location": {
        "en": "Your village", "hi": "आपका गाँव", "pa": "ਤੁਹਾਡਾ ਪਿੰਡ", "mr": "तुमचे गाव",
    },
    "location_note": {
        "en": "Used to pull the live forecast over your field.",
        "hi": "आपके खेत के मौसम का ताज़ा पूर्वानुमान लाने के लिए।",
        "pa": "ਤੁਹਾਡੇ ਖੇਤ ਦੇ ਮੌਸਮ ਦੀ ਤਾਜ਼ਾ ਭਵਿੱਖਬਾਣੀ ਲਿਆਉਣ ਲਈ।",
        "mr": "तुमच्या शेतावरील हवामानाचा ताजा अंदाज आणण्यासाठी.",
    },
    "location_placeholder": {
        "en": "Nashik · Ludhiana · Varanasi",
        "hi": "अंग्रेज़ी में, जैसे: Nashik · Ludhiana",
        "pa": "ਅੰਗਰੇਜ਼ੀ ਵਿੱਚ, ਜਿਵੇਂ: Nashik · Ludhiana",
        "mr": "इंग्रजीत, उदा.: Nashik · Ludhiana",
    },
    "ask_button": {
        "en": "Ask the assistant", "hi": "सहायक से पूछिए",
        "pa": "ਸਹਾਇਕ ਨੂੰ ਪੁੱਛੋ", "mr": "सहाय्यकाला विचारा",
    },
    "eyebrow_detected": {
        "en": "Question language", "hi": "सवाल की भाषा",
        "pa": "ਸਵਾਲ ਦੀ ਭਾਸ਼ਾ", "mr": "प्रश्नाची भाषा",
    },
    "pending": {
        "en": "Awaiting your question", "hi": "आपके सवाल का इंतज़ार",
        "pa": "ਤੁਹਾਡੇ ਸਵਾਲ ਦੀ ਉਡੀਕ", "mr": "तुमच्या प्रश्नाची प्रतीक्षा",
    },
    "mode_typed": {"en": "typed", "hi": "लिखकर", "pa": "ਲਿਖ ਕੇ", "mr": "लिहून"},
    "mode_voice": {"en": "voice", "hi": "आवाज़ से", "pa": "ਆਵਾਜ਼ ਨਾਲ", "mr": "आवाजाने"},
    "eyebrow_try": {
        "en": "Try asking", "hi": "ऐसे पूछ सकते हैं", "pa": "ਇੰਝ ਪੁੱਛ ਸਕਦੇ ਹੋ",
        "mr": "असे विचारू शकता",
    },

    # ── Answer panel ─────────────────────────────────────────────────────────
    "eyebrow_response": {"en": "Answer", "hi": "जवाब", "pa": "ਜਵਾਬ", "mr": "उत्तर"},
    "answer_note": {
        "en": "Advice is shown and spoken in English.",
        "hi": "सलाह अंग्रेज़ी में दिखाई और सुनाई जाती है।",
        "pa": "ਸਲਾਹ ਅੰਗਰੇਜ਼ੀ ਵਿੱਚ ਦਿਖਾਈ ਅਤੇ ਸੁਣਾਈ ਜਾਂਦੀ ਹੈ।",
        "mr": "सल्ला इंग्रजीत दाखवला आणि ऐकवला जातो.",
    },
    "answer_placeholder": {
        "en": "Your advice will appear here.", "hi": "आपकी सलाह यहाँ दिखेगी।",
        "pa": "ਤੁਹਾਡੀ ਸਲਾਹ ਇੱਥੇ ਦਿਖਾਈ ਦੇਵੇਗੀ।", "mr": "तुमचा सल्ला येथे दिसेल.",
    },
    "audio_label": {
        "en": "Listen to the answer", "hi": "जवाब सुनिए",
        "pa": "ਜਵਾਬ ਸੁਣੋ", "mr": "उत्तर ऐका",
    },
    "eyebrow_say_aloud": {
        "en": "Or say it aloud", "hi": "या बोलकर पूछिए",
        "pa": "ਜਾਂ ਬੋਲ ਕੇ ਪੁੱਛੋ", "mr": "किंवा बोलून विचारा",
    },
    "tools_idle": {
        "en": "Answers come only from these sources",
        "hi": "जवाब सिर्फ़ इन्हीं स्रोतों से आते हैं",
        "pa": "ਜਵਾਬ ਸਿਰਫ਼ ਇਨ੍ਹਾਂ ਸਰੋਤਾਂ ਤੋਂ ਆਉਂਦੇ ਹਨ",
        "mr": "उत्तरे फक्त या स्रोतांमधूनच येतात",
    },
    "tools_used": {  # {n} = number of sources used
        "en": "{n} of 3 sources consulted", "hi": "3 में से {n} स्रोत देखे गए",
        "pa": "3 ਵਿੱਚੋਂ {n} ਸਰੋਤ ਵੇਖੇ ਗਏ", "mr": "3 पैकी {n} स्रोत तपासले",
    },
    "tools_none": {
        "en": "Answered without external sources", "hi": "बाहरी स्रोतों के बिना जवाब दिया",
        "pa": "ਬਾਹਰੀ ਸਰੋਤਾਂ ਤੋਂ ਬਿਨਾਂ ਜਵਾਬ ਦਿੱਤਾ", "mr": "बाह्य स्रोतांशिवाय उत्तर दिले",
    },
    "tool_crop": {"en": "Crop knowledge", "hi": "फसल जानकारी", "pa": "ਫ਼ਸਲ ਜਾਣਕਾਰੀ", "mr": "पीक माहिती"},
    "tool_weather": {"en": "Weather", "hi": "मौसम", "pa": "ਮੌਸਮ", "mr": "हवामान"},
    "tool_scheme": {"en": "Govt scheme", "hi": "सरकारी योजना", "pa": "ਸਰਕਾਰੀ ਯੋਜਨਾ", "mr": "सरकारी योजना"},
    "chip_used": {"en": "used", "hi": "उपयोग हुआ", "pa": "ਵਰਤਿਆ", "mr": "वापरले"},
    "chip_idle": {"en": "idle", "hi": "उपयोग नहीं", "pa": "ਵਰਤਿਆ ਨਹੀਂ", "mr": "वापरले नाही"},

    # ── Diagnostics & footer ─────────────────────────────────────────────────
    "diag": {
        "en": "How this answer was made", "hi": "यह जवाब कैसे बना",
        "pa": "ਇਹ ਜਵਾਬ ਕਿਵੇਂ ਬਣਿਆ", "mr": "हे उत्तर कसे तयार झाले",
    },
    "heard_label": {"en": "Heard", "hi": "सुना गया", "pa": "ਸੁਣਿਆ ਗਿਆ", "mr": "ऐकलेले"},
    "heard_placeholder": {
        "en": "Your words, as transcribed.", "hi": "आपके शब्द, जैसे लिखे गए।",
        "pa": "ਤੁਹਾਡੇ ਸ਼ਬਦ, ਜਿਵੇਂ ਲਿਖੇ ਗਏ।", "mr": "तुमचे शब्द, जसे लिहिले गेले.",
    },
    "english_label": {
        "en": "English translation", "hi": "अंग्रेज़ी अनुवाद",
        "pa": "ਅੰਗਰੇਜ਼ੀ ਅਨੁਵਾਦ", "mr": "इंग्रजी भाषांतर",
    },
    "english_placeholder": {
        "en": "The English the agent reasoned over.",
        "hi": "वह अंग्रेज़ी पाठ जिस पर सहायक ने विचार किया।",
        "pa": "ਉਹ ਅੰਗਰੇਜ਼ੀ ਪਾਠ ਜਿਸ ਉੱਤੇ ਸਹਾਇਕ ਨੇ ਵਿਚਾਰ ਕੀਤਾ।",
        "mr": "सहाय्यकाने ज्या इंग्रजी मजकुरावर विचार केला तो.",
    },
    "intent_label": {"en": "Intent", "hi": "सवाल का प्रकार", "pa": "ਸਵਾਲ ਦੀ ਕਿਸਮ", "mr": "प्रश्नाचा प्रकार"},
    "trace_label": {"en": "Trace", "hi": "प्रक्रिया लॉग", "pa": "ਪ੍ਰਕਿਰਿਆ ਲੌਗ", "mr": "प्रक्रिया लॉग"},
    "footer_left": {
        "en": "Built for Indian farmers", "hi": "भारतीय किसानों के लिए बनाया गया",
        "pa": "ਭਾਰਤੀ ਕਿਸਾਨਾਂ ਲਈ ਬਣਾਇਆ ਗਿਆ", "mr": "भारतीय शेतकऱ्यांसाठी बनवले",
    },

    # ── Messages & errors ────────────────────────────────────────────────────
    "err_no_input": {
        "en": "Type a question above, or tap the microphone and speak.",
        "hi": "ऊपर सवाल लिखिए, या माइक दबाकर बोलिए।",
        "pa": "ਉੱਪਰ ਸਵਾਲ ਲਿਖੋ, ਜਾਂ ਮਾਈਕ ਦਬਾ ਕੇ ਬੋਲੋ।",
        "mr": "वर प्रश्न लिहा, किंवा माइक दाबून बोला.",
    },
    "err_no_input_lite": {
        "en": "Type a question above.", "hi": "ऊपर सवाल लिखिए।",
        "pa": "ਉੱਪਰ ਸਵਾਲ ਲਿਖੋ।", "mr": "वर प्रश्न लिहा.",
    },
    "err_stt": {  # {err} = technical error text
        "en": "Speech recognition failed: {err}",
        "hi": "आवाज़ पहचानने में दिक्कत हुई: {err}",
        "pa": "ਆਵਾਜ਼ ਪਛਾਣਨ ਵਿੱਚ ਦਿੱਕਤ ਆਈ: {err}",
        "mr": "आवाज ओळखण्यात अडचण आली: {err}",
    },
    "err_type_english": {
        "en": "Please type in English — or choose your language above and ask with the microphone.",
        "hi": "कृपया अंग्रेज़ी में लिखिए — या ऊपर अपनी भाषा चुनकर माइक से पूछिए।",
        "pa": "ਕਿਰਪਾ ਕਰਕੇ ਅੰਗਰੇਜ਼ੀ ਵਿੱਚ ਲਿਖੋ — ਜਾਂ ਉੱਪਰ ਆਪਣੀ ਭਾਸ਼ਾ ਚੁਣ ਕੇ ਮਾਈਕ ਨਾਲ ਪੁੱਛੋ।",
        "mr": "कृपया इंग्रजीत लिहा — किंवा वर तुमची भाषा निवडून माइकने विचारा.",
    },
    "err_type_english_lite": {
        "en": "Please type your question in English.",
        "hi": "कृपया अपना सवाल अंग्रेज़ी में लिखिए।",
        "pa": "ਕਿਰਪਾ ਕਰਕੇ ਆਪਣਾ ਸਵਾਲ ਅੰਗਰੇਜ਼ੀ ਵਿੱਚ ਲਿਖੋ।",
        "mr": "कृपया तुमचा प्रश्न इंग्रजीत लिहा.",
    },

    # ══ Voice + regional build (Groq, or IndicTrans2) ════════════════════════
    # Used instead of the "in English" wording above when the app can hear and
    # answer every language.
    "hero_body_voice": {
        "en": "Tap the microphone and ask about your crop, the weather over your field, "
              "or a government scheme — in your own language. The answer is spoken back "
              "to you.",
        "hi": "माइक दबाइए और अपनी फसल, खेत के मौसम या किसी सरकारी योजना के बारे में "
              "अपनी भाषा में पूछिए। जवाब बोलकर सुनाया जाएगा।",
        "pa": "ਮਾਈਕ ਦਬਾਓ ਅਤੇ ਆਪਣੀ ਫ਼ਸਲ, ਖੇਤ ਦੇ ਮੌਸਮ ਜਾਂ ਕਿਸੇ ਸਰਕਾਰੀ ਸਕੀਮ ਬਾਰੇ "
              "ਆਪਣੀ ਭਾਸ਼ਾ ਵਿੱਚ ਪੁੱਛੋ। ਜਵਾਬ ਬੋਲ ਕੇ ਸੁਣਾਇਆ ਜਾਵੇਗਾ।",
        "mr": "माइक दाबा आणि तुमचे पीक, शेतातील हवामान किंवा एखाद्या सरकारी योजनेबद्दल "
              "तुमच्या भाषेत विचारा. उत्तर बोलून ऐकवले जाईल.",
    },
    "mic_note_auto": {  # {language} = the chosen language's name
        "en": "Tap the microphone, ask in {language}, then tap stop. The answer plays by itself.",
        "hi": "माइक दबाइए, {language} में पूछिए, फिर रोकिए। जवाब अपने-आप सुनाई देगा।",
        "pa": "ਮਾਈਕ ਦਬਾਓ, {language} ਵਿੱਚ ਪੁੱਛੋ, ਫਿਰ ਰੋਕੋ। ਜਵਾਬ ਆਪਣੇ-ਆਪ ਸੁਣਾਈ ਦੇਵੇਗਾ।",
        "mr": "माइक दाबा, {language}मध्ये विचारा, मग थांबवा. उत्तर आपोआप ऐकू येईल.",
    },
    "eyebrow_or_type_any": {"en": "Or type", "hi": "या लिखिए", "pa": "ਜਾਂ ਲਿਖੋ", "mr": "किंवा लिहा"},
    "text_placeholder_native": {
        "en": "Will it rain in Pune tomorrow? Any scheme for irrigation?",
        "hi": "यहाँ लिखिए, जैसे: क्या कल पुणे में बारिश होगी?",
        "pa": "ਇੱਥੇ ਲਿਖੋ, ਜਿਵੇਂ: ਕੀ ਕੱਲ੍ਹ ਲੁਧਿਆਣਾ ਵਿੱਚ ਮੀਂਹ ਪਵੇਗਾ?",
        "mr": "येथे लिहा, उदा.: उद्या नाशिकमध्ये पाऊस येईल का?",
    },
    "location_note_voice": {
        "en": "Say your village in the question, type it here, or tap 📍 once — it is remembered.",
        "hi": "सवाल में अपने गाँव का नाम बोलिए, यहाँ लिखिए, या एक बार 📍 दबाइए — याद रखा जाएगा।",
        "pa": "ਸਵਾਲ ਵਿੱਚ ਆਪਣੇ ਪਿੰਡ ਦਾ ਨਾਮ ਬੋਲੋ, ਇੱਥੇ ਲਿਖੋ, ਜਾਂ ਇੱਕ ਵਾਰ 📍 ਦਬਾਓ — ਯਾਦ ਰੱਖਿਆ ਜਾਵੇਗਾ।",
        "mr": "प्रश्नात तुमच्या गावाचे नाव सांगा, येथे लिहा, किंवा एकदा 📍 दाबा — लक्षात ठेवले जाईल.",
    },
    "location_placeholder_native": {
        "en": "Your village or town", "hi": "आपका गाँव या शहर",
        "pa": "ਤੁਹਾਡਾ ਪਿੰਡ ਜਾਂ ਸ਼ਹਿਰ", "mr": "तुमचे गाव किंवा शहर",
    },
    "gps_button": {
        "en": "📍 Use my location", "hi": "📍 मेरी लोकेशन लें",
        "pa": "📍 ਮੇਰੀ ਲੋਕੇਸ਼ਨ ਲਓ", "mr": "📍 माझे ठिकाण वापरा",
    },
    "your_location": {
        "en": "your location", "hi": "आपकी जगह", "pa": "ਤੁਹਾਡੀ ਥਾਂ", "mr": "तुमचे ठिकाण",
    },
    "eyebrow_can_help": {
        "en": "What I can help with", "hi": "मैं किसमें मदद कर सकता हूँ",
        "pa": "ਮੈਂ ਕਿਸ ਵਿੱਚ ਮਦਦ ਕਰ ਸਕਦਾ ਹਾਂ", "mr": "मी कशात मदत करू शकतो",
    },
    "help_crop": {  # {count} = how many crops the guide covers
        "en": "🌾 Crop care — fertilizer, water, pests and disease for {count} crops: wheat, "
              "rice, cotton, sugarcane, soybean, chickpea, potato, banana and more",
        "hi": "🌾 फसल की देखभाल — {count} फसलों के लिए खाद, पानी, कीड़े और रोग: गेहूं, धान, "
              "कपास, गन्ना, सोयाबीन, चना, आलू, केला और भी",
        "pa": "🌾 ਫ਼ਸਲ ਦੀ ਸੰਭਾਲ — {count} ਫ਼ਸਲਾਂ ਲਈ ਖਾਦ, ਪਾਣੀ, ਕੀੜੇ ਅਤੇ ਰੋਗ: ਕਣਕ, ਝੋਨਾ, "
              "ਕਪਾਹ, ਗੰਨਾ, ਸਰ੍ਹੋਂ, ਆਲੂ, ਮੱਕੀ, ਮੂੰਗੀ ਅਤੇ ਹੋਰ",
        "mr": "🌾 पिकाची काळजी — {count} पिकांसाठी खत, पाणी, कीड आणि रोग: ऊस, कापूस, "
              "सोयाबीन, कांदा, तूर, हरभरा, ज्वारी, केळी आणि इतर",
    },
    "help_weather": {
        "en": "🌦 Weather — rain, heat and wind for your village, and whether today is "
              "good to spray or irrigate",
        "hi": "🌦 मौसम — आपके गाँव में बारिश, गर्मी और हवा, और आज छिड़काव या सिंचाई "
              "करें या नहीं",
        "pa": "🌦 ਮੌਸਮ — ਤੁਹਾਡੇ ਪਿੰਡ ਵਿੱਚ ਮੀਂਹ, ਗਰਮੀ ਅਤੇ ਹਵਾ, ਅਤੇ ਅੱਜ ਛਿੜਕਾਅ ਜਾਂ "
              "ਸਿੰਚਾਈ ਕਰੀਏ ਜਾਂ ਨਹੀਂ",
        "mr": "🌦 हवामान — तुमच्या गावातील पाऊस, उष्णता आणि वारा, आणि आज फवारणी किंवा "
              "पाणी द्यावे का",
    },
    "help_scheme": {
        "en": "🏛 Government schemes — PM-KISAN, crop insurance, Kisan Credit Card, solar "
              "pumps (PM-KUSUM), drip subsidy, farmer pension and more",
        "hi": "🏛 सरकारी योजनाएँ — पीएम किसान, फसल बीमा, किसान क्रेडिट कार्ड, सोलर पंप "
              "(कुसुम), ड्रिप सब्सिडी, किसान पेंशन और भी",
        "pa": "🏛 ਸਰਕਾਰੀ ਸਕੀਮਾਂ — ਪੀਐਮ ਕਿਸਾਨ, ਫ਼ਸਲ ਬੀਮਾ, ਕਿਸਾਨ ਕ੍ਰੈਡਿਟ ਕਾਰਡ, ਸੋਲਰ ਪੰਪ "
              "(ਕੁਸੁਮ), ਪਰਾਲੀ ਮਸ਼ੀਨ ਸਬਸਿਡੀ ਅਤੇ ਹੋਰ",
        "mr": "🏛 सरकारी योजना — पीएम किसान, नमो शेतकरी, पीक विमा, किसान क्रेडिट कार्ड, "
              "सौर पंप (कुसुम), ठिबक अनुदान आणि इतर",
    },
    "voice_question": {
        "en": "Voice question…", "hi": "आवाज़ में सवाल…",
        "pa": "ਆਵਾਜ਼ ਵਿੱਚ ਸਵਾਲ…", "mr": "आवाजातील प्रश्न…",
    },
    "new_chat": {
        "en": "↺ New conversation", "hi": "↺ नई बातचीत",
        "pa": "↺ ਨਵੀਂ ਗੱਲਬਾਤ", "mr": "↺ नवीन संभाषण",
    },
    # The big microphone button (shown through CSS, see gradio_app._mic_css)
    "mic_tap": {
        "en": "Tap to speak", "hi": "बोलने के लिए दबाएँ",
        "pa": "ਬੋਲਣ ਲਈ ਦਬਾਓ", "mr": "बोलण्यासाठी दाबा",
    },
    "mic_stop": {
        "en": "Tap to stop", "hi": "रोकने के लिए दबाएँ",
        "pa": "ਰੋਕਣ ਲਈ ਦਬਾਓ", "mr": "थांबवण्यासाठी दाबा",
    },
    "kvk_note": {
        "en": "This advice is general. For exact doses, check with your nearest "
              "Krishi Vigyan Kendra (KVK).",
        "hi": "यह सलाह सामान्य है। सही मात्रा के लिए अपने नज़दीकी कृषि विज्ञान केंद्र "
              "(KVK) से पूछें।",
        "pa": "ਇਹ ਸਲਾਹ ਆਮ ਹੈ। ਸਹੀ ਮਾਤਰਾ ਲਈ ਆਪਣੇ ਨੇੜਲੇ ਕ੍ਰਿਸ਼ੀ ਵਿਗਿਆਨ ਕੇਂਦਰ (KVK) "
              "ਤੋਂ ਪੁੱਛੋ।",
        "mr": "हा सल्ला सर्वसाधारण आहे. नेमक्या मात्रेसाठी जवळच्या कृषी विज्ञान "
              "केंद्राला (KVK) विचारा.",
    },

    # ── Questions back to the farmer (shown and spoken) ──────────────────────
    "ask_crop": {
        "en": "Which crop is this about? Please tell me its name — for example wheat, "
              "cotton, sugarcane or soybean.",
        "hi": "यह किस फसल के बारे में है? कृपया उसका नाम बताइए — जैसे गेहूं, धान, गन्ना "
              "या चना।",
        "pa": "ਇਹ ਕਿਹੜੀ ਫ਼ਸਲ ਬਾਰੇ ਹੈ? ਕਿਰਪਾ ਕਰਕੇ ਉਸਦਾ ਨਾਮ ਦੱਸੋ — ਜਿਵੇਂ ਕਣਕ, ਝੋਨਾ, "
              "ਕਪਾਹ ਜਾਂ ਗੰਨਾ।",
        "mr": "हे कोणत्या पिकाबद्दल आहे? कृपया त्याचे नाव सांगा — उदा. ऊस, कापूस, "
              "सोयाबीन किंवा कांदा.",
    },
    "ask_age": {  # {crop} = crop name in the chosen language
        "en": "How many days old is your {crop} crop? Please tell me, for example: “40 days”.",
        "hi": "आपकी {crop} की फसल कितने दिन की है? कृपया बताइए, जैसे: “40 दिन”।",
        "pa": "ਤੁਹਾਡੀ {crop} ਦੀ ਫ਼ਸਲ ਕਿੰਨੇ ਦਿਨਾਂ ਦੀ ਹੈ? ਕਿਰਪਾ ਕਰਕੇ ਦੱਸੋ, ਜਿਵੇਂ: “40 ਦਿਨ”।",
        "mr": "तुमचे पीक ({crop}) किती दिवसांचे आहे? कृपया सांगा, उदा.: “40 दिवस”.",
    },
    "ask_age_check": {  # {crop} {days} {total}
        "en": "Your {crop} crop is usually ready in about {total} days, but you said {days} "
              "days. Please check the crop's age and tell me again.",
        "hi": "{crop} की फसल आमतौर पर लगभग {total} दिन में तैयार हो जाती है, पर आपने "
              "{days} दिन बताए। कृपया फसल की उम्र जाँचकर फिर से बताइए।",
        "pa": "{crop} ਦੀ ਫ਼ਸਲ ਆਮ ਤੌਰ 'ਤੇ ਲਗਭਗ {total} ਦਿਨਾਂ ਵਿੱਚ ਤਿਆਰ ਹੋ ਜਾਂਦੀ ਹੈ, ਪਰ ਤੁਸੀਂ "
              "{days} ਦਿਨ ਦੱਸੇ। ਕਿਰਪਾ ਕਰਕੇ ਫ਼ਸਲ ਦੀ ਉਮਰ ਜਾਂਚ ਕੇ ਦੁਬਾਰਾ ਦੱਸੋ।",
        "mr": "{crop} पीक साधारणपणे सुमारे {total} दिवसांत तयार होते, पण तुम्ही {days} "
              "दिवस सांगितले. कृपया पिकाचे वय तपासून पुन्हा सांगा.",
    },
    "ask_location": {
        "en": "Which village or town are you in? Say its name, or tap “📍 Use my location”.",
        "hi": "आप किस गाँव या शहर में हैं? उसका नाम बोलिए, या “📍 मेरी लोकेशन लें” दबाइए।",
        "pa": "ਤੁਸੀਂ ਕਿਹੜੇ ਪਿੰਡ ਜਾਂ ਸ਼ਹਿਰ ਵਿੱਚ ਹੋ? ਉਸਦਾ ਨਾਮ ਬੋਲੋ, ਜਾਂ “📍 ਮੇਰੀ ਲੋਕੇਸ਼ਨ ਲਓ” ਦਬਾਓ।",
        "mr": "तुम्ही कोणत्या गावात किंवा शहरात आहात? त्याचे नाव सांगा, किंवा "
              "“📍 माझे ठिकाण वापरा” दाबा.",
    },
    "ask_place_not_found": {  # {place}
        "en": "I could not find “{place}”. Please say the name of a nearby big town or your district.",
        "hi": "मुझे “{place}” नहीं मिला। कृपया पास के किसी बड़े शहर या अपने ज़िले का नाम बताइए।",
        "pa": "ਮੈਨੂੰ “{place}” ਨਹੀਂ ਮਿਲਿਆ। ਕਿਰਪਾ ਕਰਕੇ ਨੇੜੇ ਦੇ ਕਿਸੇ ਵੱਡੇ ਸ਼ਹਿਰ ਜਾਂ ਆਪਣੇ "
              "ਜ਼ਿਲ੍ਹੇ ਦਾ ਨਾਮ ਦੱਸੋ।",
        "mr": "मला “{place}” सापडले नाही. कृपया जवळच्या मोठ्या शहराचे किंवा तुमच्या "
              "जिल्ह्याचे नाव सांगा.",
    },
    "ask_unsupported_crop": {  # {crop} = the crop as the farmer said it
        "en": "I don't have advice for {crop} yet. I can help with these crops: {crops}.",
        "hi": "अभी मेरे पास {crop} के बारे में जानकारी नहीं है। मैं इन फसलों में मदद कर "
              "सकता हूँ: {crops}।",
        "pa": "ਅਜੇ ਮੇਰੇ ਕੋਲ {crop} ਬਾਰੇ ਜਾਣਕਾਰੀ ਨਹੀਂ ਹੈ। ਮੈਂ ਇਨ੍ਹਾਂ ਫ਼ਸਲਾਂ ਵਿੱਚ ਮਦਦ ਕਰ "
              "ਸਕਦਾ ਹਾਂ: {crops}।",
        "mr": "सध्या माझ्याकडे {crop} बद्दल माहिती नाही. मी या पिकांबाबत मदत करू "
              "शकतो: {crops}.",
    },
    "ask_scheme_unknown": {
        "en": "I don't have details of that scheme. I can tell you about {schemes}.",
        "hi": "उस योजना की जानकारी मेरे पास नहीं है। मैं इनके बारे में बता सकता हूँ: "
              "{schemes}।",
        "pa": "ਉਸ ਸਕੀਮ ਦੀ ਜਾਣਕਾਰੀ ਮੇਰੇ ਕੋਲ ਨਹੀਂ ਹੈ। ਮੈਂ ਇਨ੍ਹਾਂ ਬਾਰੇ ਦੱਸ ਸਕਦਾ ਹਾਂ: "
              "{schemes}।",
        "mr": "त्या योजनेची माहिती माझ्याकडे नाही. मी यांबद्दल सांगू शकतो: {schemes}.",
    },
    "ask_offtopic": {  # {example} = a sample question in the chosen language
        "en": "I can help only with farming: crop care, the weather for your field, and "
              "government schemes for farmers. For example, ask: “{example}”",
        "hi": "मैं सिर्फ़ खेती में मदद कर सकता हूँ: फसल की देखभाल, खेत का मौसम और किसानों "
              "की सरकारी योजनाएँ। जैसे पूछिए: “{example}”",
        "pa": "ਮੈਂ ਸਿਰਫ਼ ਖੇਤੀ ਵਿੱਚ ਮਦਦ ਕਰ ਸਕਦਾ ਹਾਂ: ਫ਼ਸਲ ਦੀ ਸੰਭਾਲ, ਖੇਤ ਦਾ ਮੌਸਮ ਅਤੇ "
              "ਕਿਸਾਨਾਂ ਲਈ ਸਰਕਾਰੀ ਸਕੀਮਾਂ। ਜਿਵੇਂ ਪੁੱਛੋ: “{example}”",
        "mr": "मी फक्त शेतीविषयी मदत करू शकतो: पिकाची काळजी, शेतातील हवामान आणि "
              "शेतकऱ्यांसाठी सरकारी योजना. उदा. असे विचारा: “{example}”",
    },
    "ask_unclear": {  # {example}
        "en": "Sorry, I did not understand. Please ask again about your crop, the weather, "
              "or a government scheme. For example: “{example}”",
        "hi": "माफ़ कीजिए, मैं समझ नहीं पाया। कृपया अपनी फसल, मौसम या किसी सरकारी योजना "
              "के बारे में फिर से पूछिए। जैसे: “{example}”",
        "pa": "ਮਾਫ਼ ਕਰਨਾ, ਮੈਂ ਸਮਝ ਨਹੀਂ ਸਕਿਆ। ਕਿਰਪਾ ਕਰਕੇ ਆਪਣੀ ਫ਼ਸਲ, ਮੌਸਮ ਜਾਂ ਕਿਸੇ "
              "ਸਰਕਾਰੀ ਸਕੀਮ ਬਾਰੇ ਦੁਬਾਰਾ ਪੁੱਛੋ। ਜਿਵੇਂ: “{example}”",
        "mr": "माफ करा, मला समजले नाही. कृपया तुमचे पीक, हवामान किंवा एखाद्या सरकारी "
              "योजनेबद्दल पुन्हा विचारा. उदा.: “{example}”",
    },
    "msg_greeting": {  # {example}
        "en": "Namaste! Ask me about your crop, the weather, or a government scheme. "
              "For example: “{example}”",
        "hi": "नमस्ते! मुझसे अपनी फसल, मौसम या किसी सरकारी योजना के बारे में पूछिए। "
              "जैसे: “{example}”",
        "pa": "ਸਤ ਸ੍ਰੀ ਅਕਾਲ! ਮੈਨੂੰ ਆਪਣੀ ਫ਼ਸਲ, ਮੌਸਮ ਜਾਂ ਕਿਸੇ ਸਰਕਾਰੀ ਸਕੀਮ ਬਾਰੇ ਪੁੱਛੋ। "
              "ਜਿਵੇਂ: “{example}”",
        "mr": "नमस्कार! मला तुमचे पीक, हवामान किंवा एखाद्या सरकारी योजनेबद्दल विचारा. "
              "उदा.: “{example}”",
    },
    "note_age_for_exact": {  # {crop}
        "en": "For exact fertilizer and water advice, tell me how many days old your "
              "{crop} crop is.",
        "hi": "खाद और पानी की सही सलाह के लिए बताइए कि आपकी {crop} की फसल कितने दिन की है।",
        "pa": "ਖਾਦ ਅਤੇ ਪਾਣੀ ਦੀ ਸਹੀ ਸਲਾਹ ਲਈ ਦੱਸੋ ਕਿ ਤੁਹਾਡੀ {crop} ਦੀ ਫ਼ਸਲ ਕਿੰਨੇ ਦਿਨਾਂ ਦੀ ਹੈ।",
        "mr": "खत आणि पाण्याच्या अचूक सल्ल्यासाठी तुमचे पीक ({crop}) किती दिवसांचे आहे "
              "ते सांगा.",
    },
    "note_weather_down": {
        "en": "The weather service is not responding right now. Please ask about the "
              "weather again in a few minutes.",
        "hi": "मौसम सेवा अभी जवाब नहीं दे रही है। कृपया थोड़ी देर बाद मौसम के बारे में फिर पूछिए।",
        "pa": "ਮੌਸਮ ਸੇਵਾ ਇਸ ਵੇਲੇ ਜਵਾਬ ਨਹੀਂ ਦੇ ਰਹੀ। ਕਿਰਪਾ ਕਰਕੇ ਥੋੜ੍ਹੀ ਦੇਰ ਬਾਅਦ ਮੌਸਮ "
              "ਬਾਰੇ ਦੁਬਾਰਾ ਪੁੱਛੋ।",
        "mr": "हवामान सेवा सध्या प्रतिसाद देत नाही. कृपया थोड्या वेळाने हवामानाबद्दल "
              "पुन्हा विचारा.",
    },

    # ── Can I spray / irrigate today? (app/tools/field_work.py) ──────────────
    "fw_title": {"en": "Today in your field", "hi": "आज खेत का काम",
                 "pa": "ਅੱਜ ਖੇਤ ਦਾ ਕੰਮ", "mr": "आज शेतातील काम"},
    "fw_spray": {"en": "Spraying", "hi": "छिड़काव", "pa": "ਛਿੜਕਾਅ", "mr": "फवारणी"},
    "fw_irrigate": {"en": "Irrigation", "hi": "सिंचाई", "pa": "ਸਿੰਚਾਈ", "mr": "पाणी देणे"},
    "fw_spray_yes": {"en": "Good to spray", "hi": "छिड़काव कर सकते हैं",
                     "pa": "ਛਿੜਕਾਅ ਕਰ ਸਕਦੇ ਹੋ", "mr": "फवारणी करू शकता"},
    "fw_spray_caution": {"en": "Spray with care", "hi": "सावधानी से छिड़काव करें",
                         "pa": "ਸਾਵਧਾਨੀ ਨਾਲ ਛਿੜਕਾਅ ਕਰੋ", "mr": "काळजीपूर्वक फवारणी करा"},
    "fw_spray_no": {"en": "Don't spray now", "hi": "अभी छिड़काव न करें",
                    "pa": "ਹੁਣੇ ਛਿੜਕਾਅ ਨਾ ਕਰੋ", "mr": "आत्ता फवारणी करू नका"},
    "fw_irrigate_yes": {"en": "Good to irrigate", "hi": "सिंचाई कर सकते हैं",
                        "pa": "ਸਿੰਚਾਈ ਕਰ ਸਕਦੇ ਹੋ", "mr": "पाणी देऊ शकता"},
    "fw_irrigate_caution": {"en": "Better to wait", "hi": "रुकना बेहतर है",
                            "pa": "ਰੁਕਣਾ ਬਿਹਤਰ ਹੈ", "mr": "थांबणे चांगले"},
    "fw_irrigate_no": {"en": "Skip irrigation", "hi": "अभी सिंचाई न करें",
                       "pa": "ਹੁਣੇ ਸਿੰਚਾਈ ਨਾ ਕਰੋ", "mr": "आत्ता पाणी देऊ नका"},
    "fw_now": {"en": "now", "hi": "अभी", "pa": "ਹੁਣੇ", "mr": "आत्ता"},
    "fw_rain_now": {
        "en": "It is raining now.", "hi": "अभी बारिश हो रही है।",
        "pa": "ਹੁਣ ਮੀਂਹ ਪੈ ਰਿਹਾ ਹੈ।", "mr": "आत्ता पाऊस पडत आहे.",
    },
    "fw_rain_at": {  # {time} = "3 pm today" / "आज दोपहर 3 बजे"
        "en": "Rain is expected around {time} — it would wash the spray off.",
        "hi": "{time} के आसपास बारिश की संभावना है — दवा धुल जाएगी।",
        "pa": "{time} ਦੇ ਕਰੀਬ ਮੀਂਹ ਪੈਣ ਦੀ ਸੰਭਾਵਨਾ ਹੈ — ਦਵਾਈ ਧੁਲ ਜਾਵੇਗੀ।",
        "mr": "{time} पाऊस येण्याची शक्यता आहे — औषध धुऊन जाईल.",
    },
    "fw_windy": {
        "en": "The wind is {wind} km/h — the spray will drift away.",
        "hi": "हवा {wind} किमी/घंटा है — दवा उड़ जाएगी।",
        "pa": "ਹਵਾ {wind} ਕਿਮੀ/ਘੰਟਾ ਹੈ — ਦਵਾਈ ਉੱਡ ਜਾਵੇਗੀ।",
        "mr": "वारा {wind} किमी/तास आहे — औषध उडून जाईल.",
    },
    "fw_breezy": {
        "en": "The wind is {wind} km/h — keep the nozzle low and close to the crop.",
        "hi": "हवा {wind} किमी/घंटा है — नोज़ल नीचे और फसल के पास रखें।",
        "pa": "ਹਵਾ {wind} ਕਿਮੀ/ਘੰਟਾ ਹੈ — ਨੋਜ਼ਲ ਨੀਵੀਂ ਅਤੇ ਫ਼ਸਲ ਦੇ ਨੇੜੇ ਰੱਖੋ।",
        "mr": "वारा {wind} किमी/तास आहे — नोजल खाली आणि पिकाजवळ ठेवा.",
    },
    "fw_hot": {
        "en": "It is {temp}°C — spray drops dry up before they work.",
        "hi": "तापमान {temp}°C है — दवा की बूंदें असर से पहले सूख जाएंगी।",
        "pa": "ਤਾਪਮਾਨ {temp}°C ਹੈ — ਦਵਾਈ ਦੀਆਂ ਬੂੰਦਾਂ ਅਸਰ ਤੋਂ ਪਹਿਲਾਂ ਸੁੱਕ ਜਾਣਗੀਆਂ।",
        "mr": "तापमान {temp}°C आहे — औषधाचे थेंब परिणाम होण्याआधीच सुकतील.",
    },
    "fw_dark": {
        "en": "It is dark now — spray in daylight.",
        "hi": "अभी अंधेरा है — दिन के उजाले में छिड़काव करें।",
        "pa": "ਹੁਣ ਹਨੇਰਾ ਹੈ — ਦਿਨ ਦੀ ਰੌਸ਼ਨੀ ਵਿੱਚ ਛਿੜਕਾਅ ਕਰੋ।",
        "mr": "आता अंधार आहे — दिवसाच्या उजेडात फवारणी करा.",
    },
    "fw_calm": {
        "en": "Dry and calm for the next 6 hours.",
        "hi": "अगले 6 घंटे सूखा रहेगा और हवा शांत रहेगी।",
        "pa": "ਅਗਲੇ 6 ਘੰਟੇ ਸੁੱਕਾ ਰਹੇਗਾ ਅਤੇ ਹਵਾ ਸ਼ਾਂਤ ਰਹੇਗੀ।",
        "mr": "पुढील 6 तास कोरडे राहील आणि वारा शांत असेल.",
    },
    "fw_no_window": {
        "en": "No good time to spray in the next day — check again tomorrow.",
        "hi": "अगले एक दिन में छिड़काव का अच्छा समय नहीं है — कल फिर देखें।",
        "pa": "ਅਗਲੇ ਇੱਕ ਦਿਨ ਵਿੱਚ ਛਿੜਕਾਅ ਦਾ ਚੰਗਾ ਸਮਾਂ ਨਹੀਂ ਹੈ — ਕੱਲ੍ਹ ਫਿਰ ਵੇਖੋ।",
        "mr": "पुढील एका दिवसात फवारणीसाठी चांगली वेळ नाही — उद्या पुन्हा पाहा.",
    },
    "fw_best_spray": {
        "en": "Best time to spray: {time}.", "hi": "छिड़काव का सबसे अच्छा समय: {time}।",
        "pa": "ਛਿੜਕਾਅ ਦਾ ਸਭ ਤੋਂ ਵਧੀਆ ਸਮਾਂ: {time}।", "mr": "फवारणीची सर्वात चांगली वेळ: {time}.",
    },
    "fw_rain_mm": {
        "en": "{mm} mm of rain is expected in the next 24 hours — let the rain water the field.",
        "hi": "अगले 24 घंटों में {mm} मिमी बारिश की संभावना है — बारिश से ही खेत को पानी मिल जाएगा।",
        "pa": "ਅਗਲੇ 24 ਘੰਟਿਆਂ ਵਿੱਚ {mm} ਮਿਮੀ ਮੀਂਹ ਦੀ ਸੰਭਾਵਨਾ ਹੈ — ਮੀਂਹ ਨਾਲ ਹੀ ਖੇਤ ਨੂੰ ਪਾਣੀ ਮਿਲ ਜਾਵੇਗਾ।",
        "mr": "पुढील 24 तासांत {mm} मिमी पावसाची शक्यता आहे — पावसानेच शेताला पाणी मिळेल.",
    },
    "fw_rain_tomorrow": {
        "en": "{mm} mm of rain is expected tomorrow — wait, and check the soil after it.",
        "hi": "कल {mm} मिमी बारिश की संभावना है — रुकिए, और बारिश के बाद मिट्टी देखिए।",
        "pa": "ਕੱਲ੍ਹ {mm} ਮਿਮੀ ਮੀਂਹ ਦੀ ਸੰਭਾਵਨਾ ਹੈ — ਰੁਕੋ, ਅਤੇ ਮੀਂਹ ਤੋਂ ਬਾਅਦ ਮਿੱਟੀ ਵੇਖੋ।",
        "mr": "उद्या {mm} मिमी पावसाची शक्यता आहे — थांबा, आणि पावसानंतर माती तपासा.",
    },
    "fw_storm": {
        "en": "Strong wind up to {wind} km/h is expected — wet soil and wind can flatten "
              "tall crops.",
        "hi": "{wind} किमी/घंटा तक तेज़ हवा की संभावना है — गीली मिट्टी और तेज़ हवा से "
              "ऊँची फसल गिर सकती है।",
        "pa": "{wind} ਕਿਮੀ/ਘੰਟਾ ਤੱਕ ਤੇਜ਼ ਹਵਾ ਦੀ ਸੰਭਾਵਨਾ ਹੈ — ਗਿੱਲੀ ਮਿੱਟੀ ਅਤੇ ਤੇਜ਼ ਹਵਾ "
              "ਨਾਲ ਉੱਚੀ ਫ਼ਸਲ ਡਿੱਗ ਸਕਦੀ ਹੈ।",
        "mr": "{wind} किमी/तास पर्यंत जोरदार वाऱ्याची शक्यता आहे — ओली माती आणि वाऱ्यामुळे "
              "उंच पीक लोळू शकते.",
    },
    "fw_frost": {
        "en": "The night may drop to {temp}°C — a light irrigation in the evening protects "
              "the crop from frost.",
        "hi": "रात में तापमान {temp}°C तक गिर सकता है — शाम को हल्की सिंचाई फसल को पाले "
              "से बचाती है।",
        "pa": "ਰਾਤ ਨੂੰ ਤਾਪਮਾਨ {temp}°C ਤੱਕ ਡਿੱਗ ਸਕਦਾ ਹੈ — ਸ਼ਾਮ ਨੂੰ ਹਲਕੀ ਸਿੰਚਾਈ ਫ਼ਸਲ ਨੂੰ "
              "ਕੋਰੇ ਤੋਂ ਬਚਾਉਂਦੀ ਹੈ।",
        "mr": "रात्री तापमान {temp}°C पर्यंत खाली येऊ शकते — संध्याकाळी हलके पाणी दिल्यास "
              "पीक दंवापासून वाचते.",
    },
    "fw_heat": {
        "en": "A hot day ({temp}°C) — water in the evening or early morning, so less is lost.",
        "hi": "गर्म दिन ({temp}°C) — शाम को या सुबह जल्दी सिंचाई करें, पानी कम उड़ेगा।",
        "pa": "ਗਰਮ ਦਿਨ ({temp}°C) — ਸ਼ਾਮ ਨੂੰ ਜਾਂ ਸਵੇਰੇ ਜਲਦੀ ਸਿੰਚਾਈ ਕਰੋ, ਪਾਣੀ ਘੱਟ ਉੱਡੇਗਾ।",
        "mr": "उष्ण दिवस ({temp}°C) — संध्याकाळी किंवा पहाटे पाणी द्या, पाणी कमी वाया जाईल.",
    },
    "fw_dry": {
        "en": "No real rain is expected in the next 2 days.",
        "hi": "अगले 2 दिन ज़्यादा बारिश की संभावना नहीं है।",
        "pa": "ਅਗਲੇ 2 ਦਿਨ ਖ਼ਾਸ ਮੀਂਹ ਦੀ ਸੰਭਾਵਨਾ ਨਹੀਂ ਹੈ।",
        "mr": "पुढील 2 दिवस फारसा पाऊस अपेक्षित नाही.",
    },
    "fw_soil_check": {
        "en": "Water only if the soil is dry about 5 cm down.",
        "hi": "पानी तभी दें जब मिट्टी लगभग 5 सेमी गहराई तक सूखी हो।",
        "pa": "ਪਾਣੀ ਤਾਂ ਹੀ ਲਾਓ ਜੇ ਮਿੱਟੀ ਲਗਭਗ 5 ਸੈਮੀ ਡੂੰਘਾਈ ਤੱਕ ਸੁੱਕੀ ਹੋਵੇ।",
        "mr": "माती सुमारे 5 सेमी खोलीपर्यंत कोरडी असेल तरच पाणी द्या.",
    },
    "fw_best_irrigate": {
        "en": "Best time to irrigate: {time}.", "hi": "सिंचाई का सबसे अच्छा समय: {time}।",
        "pa": "ਸਿੰਚਾਈ ਦਾ ਸਭ ਤੋਂ ਵਧੀਆ ਸਮਾਂ: {time}।", "mr": "पाणी देण्याची सर्वात चांगली वेळ: {time}.",
    },

    # ── Which schemes can I get? (app/tools/eligibility.py) ──────────────────
    "el_button": {"en": "✅ Which schemes can I get?", "hi": "✅ मुझे कौन सी योजनाएँ मिल सकती हैं?",
                  "pa": "✅ ਮੈਨੂੰ ਕਿਹੜੀਆਂ ਸਕੀਮਾਂ ਮਿਲ ਸਕਦੀਆਂ ਹਨ?", "mr": "✅ मला कोणत्या योजना मिळू शकतात?"},
    "el_title": {"en": "Which schemes can I get?", "hi": "मुझे कौन सी योजनाएँ मिल सकती हैं?",
                 "pa": "ਮੈਨੂੰ ਕਿਹੜੀਆਂ ਸਕੀਮਾਂ ਮਿਲ ਸਕਦੀਆਂ ਹਨ?", "mr": "मला कोणत्या योजना मिळू शकतात?"},
    "el_intro": {"en": "5 quick questions — just tap an answer.",
                 "hi": "5 छोटे सवाल — बस जवाब पर दबाइए।",
                 "pa": "5 ਛੋਟੇ ਸਵਾਲ — ਬੱਸ ਜਵਾਬ ਤੇ ਦਬਾਓ।", "mr": "5 छोटे प्रश्न — फक्त उत्तरावर दाबा."},
    "el_step": {"en": "Question {n} of {total}", "hi": "सवाल {n} / {total}",
                "pa": "ਸਵਾਲ {n} / {total}", "mr": "प्रश्न {n} / {total}"},
    "el_back": {"en": "Back", "hi": "पीछे", "pa": "ਪਿੱਛੇ", "mr": "मागे"},
    "el_q_state": {"en": "Which state is your farm in?", "hi": "आपका खेत किस राज्य में है?",
                   "pa": "ਤੁਹਾਡਾ ਖੇਤ ਕਿਹੜੇ ਰਾਜ ਵਿੱਚ ਹੈ?", "mr": "तुमचे शेत कोणत्या राज्यात आहे?"},
    "el_a_state_mh": {"en": "Maharashtra", "hi": "महाराष्ट्र", "pa": "ਮਹਾਰਾਸ਼ਟਰ", "mr": "महाराष्ट्र"},
    "el_a_state_pb": {"en": "Punjab", "hi": "पंजाब", "pa": "ਪੰਜਾਬ", "mr": "पंजाब"},
    "el_a_state_hr": {"en": "Haryana", "hi": "हरियाणा", "pa": "ਹਰਿਆਣਾ", "mr": "हरियाणा"},
    "el_a_state_up": {"en": "Uttar Pradesh", "hi": "उत्तर प्रदेश", "pa": "ਉੱਤਰ ਪ੍ਰਦੇਸ਼", "mr": "उत्तर प्रदेश"},
    "el_a_state_dl": {"en": "Delhi", "hi": "दिल्ली", "pa": "ਦਿੱਲੀ", "mr": "दिल्ली"},
    "el_a_state_other": {"en": "Another state", "hi": "कोई और राज्य", "pa": "ਕੋਈ ਹੋਰ ਰਾਜ",
                         "mr": "दुसरे राज्य"},
    "el_q_land": {"en": "Whose land do you farm?", "hi": "आप किसकी ज़मीन पर खेती करते हैं?",
                  "pa": "ਤੁਸੀਂ ਕਿਸ ਦੀ ਜ਼ਮੀਨ ਤੇ ਖੇਤੀ ਕਰਦੇ ਹੋ?", "mr": "तुम्ही कोणाच्या जमिनीवर शेती करता?"},
    "el_a_land_own": {"en": "My own land (in my family's name)",
                      "hi": "अपनी ज़मीन (परिवार के नाम पर)",
                      "pa": "ਆਪਣੀ ਜ਼ਮੀਨ (ਪਰਿਵਾਰ ਦੇ ਨਾਮ ਤੇ)", "mr": "स्वतःची जमीन (कुटुंबाच्या नावावर)"},
    "el_a_land_lease": {"en": "Rented / sharecropping (batai)", "hi": "किराए या बटाई पर",
                        "pa": "ਠੇਕੇ ਜਾਂ ਹਿੱਸੇ ਤੇ", "mr": "भाड्याने / बटाईने"},
    "el_a_land_none": {"en": "I have no farmland", "hi": "मेरे पास खेती की ज़मीन नहीं है",
                       "pa": "ਮੇਰੇ ਕੋਲ ਖੇਤੀ ਦੀ ਜ਼ਮੀਨ ਨਹੀਂ ਹੈ", "mr": "माझ्याकडे शेतजमीन नाही"},
    "el_q_size": {"en": "How much land?", "hi": "कितनी ज़मीन है?", "pa": "ਕਿੰਨੀ ਜ਼ਮੀਨ ਹੈ?",
                  "mr": "किती जमीन आहे?"},
    "el_a_size_small": {"en": "Up to 5 acres (2 hectares)", "hi": "5 एकड़ (2 हेक्टेयर) तक",
                        "pa": "5 ਏਕੜ (2 ਹੈਕਟੇਅਰ) ਤੱਕ", "mr": "5 एकर (2 हेक्टर) पर्यंत"},
    "el_a_size_large": {"en": "More than 5 acres", "hi": "5 एकड़ से ज़्यादा",
                        "pa": "5 ਏਕੜ ਤੋਂ ਵੱਧ", "mr": "5 एकरपेक्षा जास्त"},
    "el_q_age": {"en": "How old are you?", "hi": "आपकी उम्र कितनी है?", "pa": "ਤੁਹਾਡੀ ਉਮਰ ਕਿੰਨੀ ਹੈ?",
                 "mr": "तुमचे वय किती आहे?"},
    "el_a_age_young": {"en": "18 to 40", "hi": "18 से 40", "pa": "18 ਤੋਂ 40", "mr": "18 ते 40"},
    "el_a_age_middle": {"en": "41 to 60", "hi": "41 से 60", "pa": "41 ਤੋਂ 60", "mr": "41 ते 60"},
    "el_a_age_senior": {"en": "Over 60", "hi": "60 से ज़्यादा", "pa": "60 ਤੋਂ ਵੱਧ", "mr": "60 पेक्षा जास्त"},
    "el_q_tax": {
        "en": "Does anyone in your family pay income tax, or have a government job or pension?",
        "hi": "क्या आपके परिवार में कोई आयकर देता है, या सरकारी नौकरी या पेंशन पाता है?",
        "pa": "ਕੀ ਤੁਹਾਡੇ ਪਰਿਵਾਰ ਵਿੱਚ ਕੋਈ ਇਨਕਮ ਟੈਕਸ ਭਰਦਾ ਹੈ, ਜਾਂ ਸਰਕਾਰੀ ਨੌਕਰੀ ਜਾਂ ਪੈਨਸ਼ਨ ਲੈਂਦਾ ਹੈ?",
        "mr": "तुमच्या कुटुंबात कोणी आयकर भरतो, किंवा सरकारी नोकरी किंवा पेन्शन घेतो का?",
    },
    "el_a_tax_no": {"en": "No", "hi": "नहीं", "pa": "ਨਹੀਂ", "mr": "नाही"},
    "el_a_tax_yes": {"en": "Yes", "hi": "हाँ", "pa": "ਹਾਂ", "mr": "हो"},
    "el_summary": {"en": "You can apply for {count} schemes", "hi": "आप {count} योजनाओं के लिए आवेदन कर सकते हैं",
                   "pa": "ਤੁਸੀਂ {count} ਸਕੀਮਾਂ ਲਈ ਅਰਜ਼ੀ ਦੇ ਸਕਦੇ ਹੋ", "mr": "तुम्ही {count} योजनांसाठी अर्ज करू शकता"},
    "el_yes": {"en": "You can apply", "hi": "आवेदन कर सकते हैं", "pa": "ਅਰਜ਼ੀ ਦੇ ਸਕਦੇ ਹੋ",
               "mr": "अर्ज करू शकता"},
    "el_maybe": {"en": "Check first", "hi": "पहले जाँच लें", "pa": "ਪਹਿਲਾਂ ਜਾਂਚ ਲਓ", "mr": "आधी तपासा"},
    "el_no": {"en": "Not for you", "hi": "आपके लिए नहीं", "pa": "ਤੁਹਾਡੇ ਲਈ ਨਹੀਂ", "mr": "तुमच्यासाठी नाही"},
    "el_others": {"en": "Not for you ({count})", "hi": "आपके लिए नहीं ({count})",
                  "pa": "ਤੁਹਾਡੇ ਲਈ ਨਹੀਂ ({count})", "mr": "तुमच्यासाठी नाही ({count})"},
    "el_r_need_own_land": {"en": "Only for farmers with land in their own family's name.",
                           "hi": "सिर्फ़ उन किसानों के लिए जिनकी ज़मीन अपने परिवार के नाम पर है।",
                           "pa": "ਸਿਰਫ਼ ਉਨ੍ਹਾਂ ਕਿਸਾਨਾਂ ਲਈ ਜਿਨ੍ਹਾਂ ਦੀ ਜ਼ਮੀਨ ਆਪਣੇ ਪਰਿਵਾਰ ਦੇ ਨਾਮ ਤੇ ਹੈ।",
                           "mr": "फक्त ज्यांची जमीन स्वतःच्या कुटुंबाच्या नावावर आहे त्या शेतकऱ्यांसाठी."},
    "el_r_need_land": {"en": "Only for people who farm land.", "hi": "सिर्फ़ खेती करने वालों के लिए।",
                       "pa": "ਸਿਰਫ਼ ਖੇਤੀ ਕਰਨ ਵਾਲਿਆਂ ਲਈ।", "mr": "फक्त शेती करणाऱ्यांसाठी."},
    "el_r_taxpayer": {"en": "Not for families with an income-tax payer, a government job or a pension.",
                      "hi": "जिस परिवार में कोई आयकर देता है या सरकारी नौकरी/पेंशन है, उसके लिए नहीं।",
                      "pa": "ਜਿਸ ਪਰਿਵਾਰ ਵਿੱਚ ਕੋਈ ਇਨਕਮ ਟੈਕਸ ਭਰਦਾ ਹੈ ਜਾਂ ਸਰਕਾਰੀ ਨੌਕਰੀ/ਪੈਨਸ਼ਨ ਹੈ, ਉਸ ਲਈ ਨਹੀਂ।",
                      "mr": "ज्या कुटुंबात कोणी आयकर भरतो किंवा सरकारी नोकरी/पेन्शन आहे, त्यांच्यासाठी नाही."},
    "el_r_taxpayer_pension": {
        "en": "Not for income-tax payers or people with a government, EPFO or NPS pension.",
        "hi": "आयकर देने वालों या सरकारी, EPFO या NPS पेंशन वालों के लिए नहीं।",
        "pa": "ਇਨਕਮ ਟੈਕਸ ਭਰਨ ਵਾਲਿਆਂ ਜਾਂ ਸਰਕਾਰੀ, EPFO ਜਾਂ NPS ਪੈਨਸ਼ਨ ਵਾਲਿਆਂ ਲਈ ਨਹੀਂ।",
        "mr": "आयकर भरणाऱ्यांसाठी किंवा सरकारी, EPFO किंवा NPS पेन्शन असणाऱ्यांसाठी नाही.",
    },
    "el_r_only_mh": {"en": "Only for farmers in Maharashtra.", "hi": "सिर्फ़ महाराष्ट्र के किसानों के लिए।",
                     "pa": "ਸਿਰਫ਼ ਮਹਾਰਾਸ਼ਟਰ ਦੇ ਕਿਸਾਨਾਂ ਲਈ।", "mr": "फक्त महाराष्ट्रातील शेतकऱ्यांसाठी."},
    "el_r_with_pmkisan": {"en": "Comes with PM-KISAN — keep your e-KYC done.",
                          "hi": "पीएम किसान के साथ मिलती है — अपना ई-केवाईसी पूरा रखें।",
                          "pa": "ਪੀਐਮ ਕਿਸਾਨ ਦੇ ਨਾਲ ਮਿਲਦੀ ਹੈ — ਆਪਣਾ ਈ-ਕੇਵਾਈਸੀ ਪੂਰਾ ਰੱਖੋ।",
                          "mr": "पीएम किसानसोबत मिळते — तुमचे ई-केवायसी पूर्ण ठेवा."},
    "el_r_needs_pmkisan": {"en": "Only for families who get PM-KISAN.",
                           "hi": "सिर्फ़ उन परिवारों के लिए जिन्हें पीएम किसान मिलता है।",
                           "pa": "ਸਿਰਫ਼ ਉਨ੍ਹਾਂ ਪਰਿਵਾਰਾਂ ਲਈ ਜਿਨ੍ਹਾਂ ਨੂੰ ਪੀਐਮ ਕਿਸਾਨ ਮਿਲਦਾ ਹੈ।",
                           "mr": "फक्त पीएम किसान मिळणाऱ्या कुटुंबांसाठी."},
    "el_r_tenant_ok": {"en": "Tenants and sharecroppers can join too.",
                       "hi": "किराए और बटाई वाले किसान भी जुड़ सकते हैं।",
                       "pa": "ਠੇਕੇ ਅਤੇ ਹਿੱਸੇ ਵਾਲੇ ਕਿਸਾਨ ਵੀ ਜੁੜ ਸਕਦੇ ਹਨ।",
                       "mr": "भाड्याने व बटाईने शेती करणारेही सहभागी होऊ शकतात."},
    "el_r_kcc_allied": {"en": "Also for fish farmers and people who keep animals.",
                        "hi": "मछली पालक और पशुपालक भी ले सकते हैं।",
                        "pa": "ਮੱਛੀ ਪਾਲਕ ਅਤੇ ਪਸ਼ੂ ਪਾਲਕ ਵੀ ਲੈ ਸਕਦੇ ਹਨ।",
                        "mr": "मत्स्यपालक आणि पशुपालकही घेऊ शकतात."},
    "el_r_water": {"en": "You need a well, borewell, pond or canal water on the farm.",
                   "hi": "खेत में कुआँ, बोरवेल, तालाब या नहर का पानी होना चाहिए।",
                   "pa": "ਖੇਤ ਵਿੱਚ ਖੂਹ, ਬੋਰਵੈੱਲ, ਛੱਪੜ ਜਾਂ ਨਹਿਰੀ ਪਾਣੀ ਹੋਣਾ ਚਾਹੀਦਾ ਹੈ।",
                   "mr": "शेतात विहीर, बोअरवेल, तळे किंवा कालव्याचे पाणी असावे."},
    "el_r_owner_consent": {"en": "On rented land you need the landowner's written consent.",
                           "hi": "किराए की ज़मीन पर ज़मीन मालिक की लिखित सहमति चाहिए।",
                           "pa": "ਠੇਕੇ ਦੀ ਜ਼ਮੀਨ ਤੇ ਜ਼ਮੀਨ ਮਾਲਕ ਦੀ ਲਿਖਤੀ ਸਹਿਮਤੀ ਚਾਹੀਦੀ ਹੈ।",
                           "mr": "भाड्याच्या जमिनीवर जमीनमालकाची लेखी संमती लागते."},
    "el_r_lease7": {"en": "On rented land you need a lease of 7 years or more.",
                    "hi": "किराए की ज़मीन पर 7 साल या ज़्यादा का पट्टा चाहिए।",
                    "pa": "ਠੇਕੇ ਦੀ ਜ਼ਮੀਨ ਤੇ 7 ਸਾਲ ਜਾਂ ਵੱਧ ਦਾ ਪਟਾ ਚਾਹੀਦਾ ਹੈ।",
                    "mr": "भाड्याच्या जमिनीवर 7 वर्षे किंवा जास्त भाडेपट्टा लागतो."},
    "el_r_subsidy_55": {"en": "As a small farmer, your subsidy is 55%.",
                        "hi": "छोटे किसान होने से आपको 55% सब्सिडी मिलेगी।",
                        "pa": "ਛੋਟੇ ਕਿਸਾਨ ਹੋਣ ਕਰਕੇ ਤੁਹਾਨੂੰ 55% ਸਬਸਿਡੀ ਮਿਲੇਗੀ।",
                        "mr": "लहान शेतकरी असल्याने तुम्हाला 55% अनुदान मिळेल."},
    "el_r_subsidy_45": {"en": "With more than 5 acres, your subsidy is 45%.",
                        "hi": "5 एकड़ से ज़्यादा ज़मीन पर आपको 45% सब्सिडी मिलेगी।",
                        "pa": "5 ਏਕੜ ਤੋਂ ਵੱਧ ਜ਼ਮੀਨ ਤੇ ਤੁਹਾਨੂੰ 45% ਸਬਸਿਡੀ ਮਿਲੇਗੀ।",
                        "mr": "5 एकरपेक्षा जास्त जमीन असल्याने तुम्हाला 45% अनुदान मिळेल."},
    "el_r_small_only": {"en": "Only for farmers with up to 5 acres (2 hectares).",
                        "hi": "सिर्फ़ 5 एकड़ (2 हेक्टेयर) तक वाले किसानों के लिए।",
                        "pa": "ਸਿਰਫ਼ 5 ਏਕੜ (2 ਹੈਕਟੇਅਰ) ਤੱਕ ਵਾਲੇ ਕਿਸਾਨਾਂ ਲਈ।",
                        "mr": "फक्त 5 एकर (2 हेक्टर) पर्यंत जमीन असलेल्यांसाठी."},
    "el_r_age_40": {"en": "You can join only between 18 and 40 years of age.",
                    "hi": "इसमें सिर्फ़ 18 से 40 साल की उम्र में जुड़ सकते हैं।",
                    "pa": "ਇਸ ਵਿੱਚ ਸਿਰਫ਼ 18 ਤੋਂ 40 ਸਾਲ ਦੀ ਉਮਰ ਵਿੱਚ ਜੁੜ ਸਕਦੇ ਹੋ।",
                    "mr": "यात फक्त 18 ते 40 वयात सहभागी होता येते."},
    "el_r_contribution": {"en": "You pay Rs 55–200 a month; the government adds the same.",
                          "hi": "आप हर महीने ₹55–200 देते हैं; उतना ही सरकार जोड़ती है।",
                          "pa": "ਤੁਸੀਂ ਹਰ ਮਹੀਨੇ ₹55–200 ਭਰਦੇ ਹੋ; ਓਨਾ ਹੀ ਸਰਕਾਰ ਜੋੜਦੀ ਹੈ।",
                          "mr": "तुम्ही दरमहा ₹55–200 भरता; तेवढेच सरकार जोडते."},
    "el_r_produce": {"en": "When you have a crop to sell.", "hi": "जब आपके पास बेचने को फसल हो।",
                     "pa": "ਜਦੋਂ ਤੁਹਾਡੇ ਕੋਲ ਵੇਚਣ ਲਈ ਫ਼ਸਲ ਹੋਵੇ।", "mr": "जेव्हा तुमच्याकडे विकायला माल असेल."},
    "el_r_only_crm_states": {"en": "Only in Punjab, Haryana, Uttar Pradesh and Delhi.",
                             "hi": "सिर्फ़ पंजाब, हरियाणा, उत्तर प्रदेश और दिल्ली में।",
                             "pa": "ਸਿਰਫ਼ ਪੰਜਾਬ, ਹਰਿਆਣਾ, ਉੱਤਰ ਪ੍ਰਦੇਸ਼ ਅਤੇ ਦਿੱਲੀ ਵਿੱਚ।",
                             "mr": "फक्त पंजाब, हरियाणा, उत्तर प्रदेश आणि दिल्लीत."},
    "el_where_csc_online": {"en": "Apply online at pmkisan.gov.in or at a CSC centre.",
                            "hi": "pmkisan.gov.in पर या CSC केंद्र पर आवेदन करें।",
                            "pa": "pmkisan.gov.in ਤੇ ਜਾਂ CSC ਕੇਂਦਰ ਤੇ ਅਰਜ਼ੀ ਦਿਓ।",
                            "mr": "pmkisan.gov.in वर किंवा CSC केंद्रात अर्ज करा."},
    "el_where_bank_csc": {"en": "At your bank, a CSC centre or pmfby.gov.in — before the season's last date.",
                          "hi": "अपने बैंक, CSC केंद्र या pmfby.gov.in पर — मौसम की आख़िरी तारीख से पहले।",
                          "pa": "ਆਪਣੇ ਬੈਂਕ, CSC ਕੇਂਦਰ ਜਾਂ pmfby.gov.in ਤੇ — ਸੀਜ਼ਨ ਦੀ ਆਖ਼ਰੀ ਤਾਰੀਖ਼ ਤੋਂ ਪਹਿਲਾਂ।",
                          "mr": "तुमच्या बँकेत, CSC केंद्रात किंवा pmfby.gov.in वर — हंगामाच्या शेवटच्या तारखेपूर्वी."},
    "el_where_bank": {"en": "At your bank branch.", "hi": "अपनी बैंक शाखा में।",
                      "pa": "ਆਪਣੀ ਬੈਂਕ ਸ਼ਾਖਾ ਵਿੱਚ।", "mr": "तुमच्या बँक शाखेत."},
    "el_where_agri_office": {"en": "At the agriculture office, or soilhealth.dac.gov.in.",
                             "hi": "कृषि कार्यालय में, या soilhealth.dac.gov.in पर।",
                             "pa": "ਖੇਤੀਬਾੜੀ ਦਫ਼ਤਰ ਵਿੱਚ, ਜਾਂ soilhealth.dac.gov.in ਤੇ।",
                             "mr": "कृषी कार्यालयात, किंवा soilhealth.dac.gov.in वर."},
    "el_where_csc_free": {"en": "At a CSC centre — joining is free.", "hi": "CSC केंद्र पर — जुड़ना मुफ़्त है।",
                          "pa": "CSC ਕੇਂਦਰ ਤੇ — ਜੁੜਨਾ ਮੁਫ਼ਤ ਹੈ।", "mr": "CSC केंद्रात — सहभाग मोफत आहे."},
    "el_where_auto": {"en": "No form — it comes with PM-KISAN.", "hi": "कोई फ़ॉर्म नहीं — पीएम किसान के साथ आती है।",
                      "pa": "ਕੋਈ ਫ਼ਾਰਮ ਨਹੀਂ — ਪੀਐਮ ਕਿਸਾਨ ਦੇ ਨਾਲ ਆਉਂਦੀ ਹੈ।",
                      "mr": "अर्ज नाही — पीएम किसानसोबत मिळते."},
    "el_where_state_agency": {"en": "On your state agency's PM-KUSUM portal — never pay a 'registration fee' to anyone else.",
                              "hi": "अपने राज्य की एजेंसी के पीएम कुसुम पोर्टल पर — किसी और को 'रजिस्ट्रेशन फीस' कभी न दें।",
                              "pa": "ਆਪਣੇ ਰਾਜ ਦੀ ਏਜੰਸੀ ਦੇ ਪੀਐਮ ਕੁਸੁਮ ਪੋਰਟਲ ਤੇ — ਕਿਸੇ ਹੋਰ ਨੂੰ 'ਰਜਿਸਟ੍ਰੇਸ਼ਨ ਫੀਸ' ਕਦੇ ਨਾ ਦਿਓ।",
                              "mr": "तुमच्या राज्याच्या संस्थेच्या पीएम कुसुम पोर्टलवर — इतर कोणालाही 'नोंदणी शुल्क' कधीही देऊ नका."},
    "el_where_state_portal": {"en": "On your state's agriculture portal (MahaDBT in Maharashtra).",
                              "hi": "अपने राज्य के कृषि पोर्टल पर (महाराष्ट्र में MahaDBT)।",
                              "pa": "ਆਪਣੇ ਰਾਜ ਦੇ ਖੇਤੀਬਾੜੀ ਪੋਰਟਲ ਤੇ (ਮਹਾਰਾਸ਼ਟਰ ਵਿੱਚ MahaDBT)।",
                              "mr": "तुमच्या राज्याच्या कृषी पोर्टलवर (महाराष्ट्रात महाडीबीटी)."},
    "el_where_mandi_app": {"en": "At the e-NAM desk in your mandi, or the e-NAM app.",
                           "hi": "अपनी मंडी के ई-नाम डेस्क पर, या ई-नाम ऐप पर।",
                           "pa": "ਆਪਣੀ ਮੰਡੀ ਦੇ ਈ-ਨਾਮ ਡੈਸਕ ਤੇ, ਜਾਂ ਈ-ਨਾਮ ਐਪ ਤੇ।",
                           "mr": "तुमच्या बाजार समितीतील ई-नाम कक्षात, किंवा ई-नाम ॲपवर."},
    "el_where_state_machinery": {"en": "On your state's farm-machinery portal, when applications open.",
                                 "hi": "आवेदन खुलने पर अपने राज्य के कृषि यंत्र पोर्टल पर।",
                                 "pa": "ਅਰਜ਼ੀਆਂ ਖੁੱਲ੍ਹਣ ਤੇ ਆਪਣੇ ਰਾਜ ਦੇ ਖੇਤੀ ਮਸ਼ੀਨਰੀ ਪੋਰਟਲ ਤੇ।",
                                 "mr": "अर्ज सुरू झाल्यावर तुमच्या राज्याच्या कृषी यंत्र पोर्टलवर."},
    "el_docs": {"en": "Keep these ready", "hi": "ये कागज़ तैयार रखें", "pa": "ਇਹ ਕਾਗ਼ਜ਼ ਤਿਆਰ ਰੱਖੋ",
                "mr": "ही कागदपत्रे तयार ठेवा"},
    "el_doc_aadhaar": {"en": "Aadhaar card", "hi": "आधार कार्ड", "pa": "ਆਧਾਰ ਕਾਰਡ", "mr": "आधार कार्ड"},
    "el_doc_bank": {"en": "Bank passbook (Aadhaar-linked)", "hi": "बैंक पासबुक (आधार से जुड़ी)",
                    "pa": "ਬੈਂਕ ਪਾਸਬੁੱਕ (ਆਧਾਰ ਨਾਲ ਜੁੜੀ)", "mr": "बँक पासबुक (आधारशी जोडलेले)"},
    "el_doc_mobile": {"en": "Mobile number", "hi": "मोबाइल नंबर", "pa": "ਮੋਬਾਈਲ ਨੰਬਰ", "mr": "मोबाइल नंबर"},
    "el_doc_land": {"en": "Land record: {record}", "hi": "ज़मीन का कागज़: {record}",
                    "pa": "ਜ਼ਮੀਨ ਦਾ ਕਾਗ਼ਜ਼: {record}", "mr": "जमिनीची कागदपत्रे: {record}"},
    "el_doc_lease": {"en": "Lease / batai agreement", "hi": "किराया / बटाई का समझौता",
                     "pa": "ਠੇਕੇ / ਹਿੱਸੇ ਦਾ ਇਕਰਾਰਨਾਮਾ", "mr": "भाडेपट्टा / बटाई करार"},
    "el_doc_photo": {"en": "Passport-size photo", "hi": "पासपोर्ट साइज़ फोटो", "pa": "ਪਾਸਪੋਰਟ ਸਾਈਜ਼ ਫ਼ੋਟੋ",
                     "mr": "पासपोर्ट आकाराचा फोटो"},
    "el_ask": {"en": "Ask about it", "hi": "इसके बारे में पूछें", "pa": "ਇਸ ਬਾਰੇ ਪੁੱਛੋ", "mr": "याबद्दल विचारा"},
    "el_ask_template": {"en": "How do I apply for {scheme}?", "hi": "{scheme} के लिए आवेदन कैसे करें?",
                        "pa": "{scheme} ਲਈ ਅਰਜ਼ੀ ਕਿਵੇਂ ਦੇਣੀ ਹੈ?", "mr": "{scheme} साठी अर्ज कसा करायचा?"},
    "el_again": {"en": "Start again", "hi": "फिर से शुरू करें", "pa": "ਫਿਰ ਤੋਂ ਸ਼ੁਰੂ ਕਰੋ", "mr": "पुन्हा सुरू करा"},
    "el_close": {"en": "Close", "hi": "बंद करें", "pa": "ਬੰਦ ਕਰੋ", "mr": "बंद करा"},
    "el_note": {"en": "This is a guide — the final check is made where you apply.",
                "hi": "यह सिर्फ़ मार्गदर्शन है — अंतिम जाँच आवेदन की जगह पर होती है।",
                "pa": "ਇਹ ਸਿਰਫ਼ ਮਾਰਗਦਰਸ਼ਨ ਹੈ — ਆਖ਼ਰੀ ਜਾਂਚ ਅਰਜ਼ੀ ਵਾਲੀ ਥਾਂ ਤੇ ਹੁੰਦੀ ਹੈ।",
                "mr": "हे फक्त मार्गदर्शन आहे — अंतिम तपासणी अर्जाच्या ठिकाणी होते."},
    "el_offer": {"en": "Answer 5 quick questions and I'll show which government schemes you can get.",
                 "hi": "5 छोटे सवालों के जवाब दीजिए, मैं बताऊँगा कि आपको कौन सी सरकारी योजनाएँ मिल सकती हैं।",
                 "pa": "5 ਛੋਟੇ ਸਵਾਲਾਂ ਦੇ ਜਵਾਬ ਦਿਓ, ਮੈਂ ਦੱਸਾਂਗਾ ਕਿ ਤੁਹਾਨੂੰ ਕਿਹੜੀਆਂ ਸਰਕਾਰੀ ਸਕੀਮਾਂ ਮਿਲ ਸਕਦੀਆਂ ਹਨ।",
                 "mr": "5 छोट्या प्रश्नांची उत्तरे द्या, मी सांगेन की तुम्हाला कोणत्या सरकारी योजना मिळू शकतात."},

    # ── Voice and service problems (shown and spoken) ────────────────────────
    "err_no_speech": {
        "en": "I could not hear you. Tap the microphone, speak clearly close to the phone, "
              "then tap stop.",
        "hi": "मुझे आपकी आवाज़ सुनाई नहीं दी। माइक दबाइए, फ़ोन के पास साफ़ बोलिए, फिर रोकिए।",
        "pa": "ਮੈਨੂੰ ਤੁਹਾਡੀ ਆਵਾਜ਼ ਸੁਣਾਈ ਨਹੀਂ ਦਿੱਤੀ। ਮਾਈਕ ਦਬਾਓ, ਫ਼ੋਨ ਦੇ ਨੇੜੇ ਸਾਫ਼ ਬੋਲੋ, "
              "ਫਿਰ ਰੋਕੋ।",
        "mr": "मला तुमचा आवाज ऐकू आला नाही. माइक दाबा, फोनजवळ स्पष्ट बोला, मग थांबवा.",
    },
    "err_busy": {
        "en": "Many farmers are asking right now. Please wait one minute and ask again.",
        "hi": "अभी बहुत किसान सवाल पूछ रहे हैं। कृपया एक मिनट रुककर फिर पूछिए।",
        "pa": "ਇਸ ਵੇਲੇ ਬਹੁਤ ਕਿਸਾਨ ਸਵਾਲ ਪੁੱਛ ਰਹੇ ਹਨ। ਕਿਰਪਾ ਕਰਕੇ ਇੱਕ ਮਿੰਟ ਰੁਕ ਕੇ ਦੁਬਾਰਾ ਪੁੱਛੋ।",
        "mr": "सध्या बरेच शेतकरी प्रश्न विचारत आहेत. कृपया एक मिनिट थांबून पुन्हा विचारा.",
    },
    "err_service": {
        "en": "The voice service is not working right now. Please try again in a few minutes.",
        "hi": "आवाज़ सेवा अभी काम नहीं कर रही है। कृपया कुछ मिनट बाद फिर कोशिश कीजिए।",
        "pa": "ਆਵਾਜ਼ ਸੇਵਾ ਇਸ ਵੇਲੇ ਕੰਮ ਨਹੀਂ ਕਰ ਰਹੀ। ਕਿਰਪਾ ਕਰਕੇ ਕੁਝ ਮਿੰਟਾਂ ਬਾਅਦ ਦੁਬਾਰਾ "
              "ਕੋਸ਼ਿਸ਼ ਕਰੋ।",
        "mr": "आवाज सेवा सध्या काम करत नाही. कृपया काही मिनिटांनी पुन्हा प्रयत्न करा.",
    },
    "err_too_long": {
        "en": "That recording is too long. Please ask in under one minute.",
        "hi": "रिकॉर्डिंग बहुत लंबी है। कृपया एक मिनट से कम में पूछिए।",
        "pa": "ਰਿਕਾਰਡਿੰਗ ਬਹੁਤ ਲੰਮੀ ਹੈ। ਕਿਰਪਾ ਕਰਕੇ ਇੱਕ ਮਿੰਟ ਤੋਂ ਘੱਟ ਵਿੱਚ ਪੁੱਛੋ।",
        "mr": "रेकॉर्डिंग खूप लांब आहे. कृपया एका मिनिटापेक्षा कमी वेळात विचारा.",
    },
    "note_english_fallback": {  # {language}
        "en": "I could not prepare the answer in {language} just now, so here it is in English.",
        "hi": "अभी {language} में जवाब तैयार नहीं हो सका, इसलिए अंग्रेज़ी में दिया है। "
              "{language} के लिए एक मिनट बाद फिर पूछिए।",
        "pa": "ਹੁਣੇ {language} ਵਿੱਚ ਜਵਾਬ ਤਿਆਰ ਨਹੀਂ ਹੋ ਸਕਿਆ, ਇਸ ਲਈ ਅੰਗਰੇਜ਼ੀ ਵਿੱਚ ਦਿੱਤਾ ਹੈ। "
              "{language} ਲਈ ਇੱਕ ਮਿੰਟ ਬਾਅਦ ਦੁਬਾਰਾ ਪੁੱਛੋ।",
        "mr": "आत्ता {language}मध्ये उत्तर तयार होऊ शकले नाही, म्हणून इंग्रजीत दिले आहे. "
              "{language}साठी एका मिनिटाने पुन्हा विचारा.",
    },

    # ── Web app (app/web) ────────────────────────────────────────────────────
    "web_greeting": {
        "en": "Namaste! How can I help your farm today?",
        "hi": "नमस्ते! आज आपके खेत के लिए क्या मदद करूँ?",
        "pa": "ਸਤ ਸ੍ਰੀ ਅਕਾਲ! ਅੱਜ ਤੁਹਾਡੇ ਖੇਤ ਲਈ ਕੀ ਮਦਦ ਕਰਾਂ?",
        "mr": "नमस्कार! आज तुमच्या शेतासाठी काय मदत करू?",
    },
    "web_choose_lang": {
        "en": "Choose your language", "hi": "अपनी भाषा चुनें",
        "pa": "ਆਪਣੀ ਭਾਸ਼ਾ ਚੁਣੋ", "mr": "तुमची भाषा निवडा",
    },
    "web_listening": {
        "en": "Listening… speak now", "hi": "सुन रहा हूँ… अब बोलिए",
        "pa": "ਸੁਣ ਰਿਹਾ ਹਾਂ… ਹੁਣ ਬੋਲੋ", "mr": "ऐकत आहे… आता बोला",
    },
    "web_thinking": {
        "en": "Thinking…", "hi": "सोच रहा हूँ…", "pa": "ਸੋਚ ਰਿਹਾ ਹਾਂ…", "mr": "विचार करत आहे…",
    },
    "web_cancel": {"en": "Cancel", "hi": "रद्द करें", "pa": "ਰੱਦ ਕਰੋ", "mr": "रद्द करा"},
    "web_ask_placeholder": {
        "en": "Type your question…", "hi": "अपना सवाल लिखिए…",
        "pa": "ਆਪਣਾ ਸਵਾਲ ਲਿਖੋ…", "mr": "तुमचा प्रश्न लिहा…",
    },
    "web_send": {"en": "Send", "hi": "भेजें", "pa": "ਭੇਜੋ", "mr": "पाठवा"},
    "web_listen": {"en": "Listen", "hi": "सुनें", "pa": "ਸੁਣੋ", "mr": "ऐका"},
    "web_pause": {"en": "Pause", "hi": "रोकें", "pa": "ਰੋਕੋ", "mr": "थांबवा"},
    "web_copy": {"en": "Copy", "hi": "कॉपी करें", "pa": "ਕਾਪੀ ਕਰੋ", "mr": "कॉपी करा"},
    "web_copied": {"en": "Copied", "hi": "कॉपी हो गया", "pa": "ਕਾਪੀ ਹੋ ਗਿਆ", "mr": "कॉपी झाले"},
    "web_share": {
        "en": "WhatsApp", "hi": "व्हाट्सऐप", "pa": "ਵਟਸਐਪ", "mr": "व्हॉट्सॲप",
    },
    "web_install": {
        "en": "Install app", "hi": "ऐप इंस्टॉल करें", "pa": "ਐਪ ਇੰਸਟਾਲ ਕਰੋ", "mr": "ॲप इंस्टॉल करा",
    },
    "web_theme": {
        "en": "Light or dark", "hi": "हल्की या गहरी थीम",
        "pa": "ਹਲਕੀ ਜਾਂ ਗੂੜ੍ਹੀ ਥੀਮ", "mr": "फिकट किंवा गडद थीम",
    },
    "web_save": {"en": "Save", "hi": "सेव करें", "pa": "ਸੇਵ ਕਰੋ", "mr": "जतन करा"},
    "web_add_village": {
        "en": "Add your village", "hi": "अपना गाँव जोड़ें",
        "pa": "ਆਪਣਾ ਪਿੰਡ ਜੋੜੋ", "mr": "तुमचे गाव जोडा",
    },
    "web_mic_denied": {
        "en": "Microphone permission is blocked. Allow it in your browser settings, "
              "or type your question.",
        "hi": "माइक की अनुमति बंद है। ब्राउज़र की सेटिंग में अनुमति दें, या सवाल लिखिए।",
        "pa": "ਮਾਈਕ ਦੀ ਇਜਾਜ਼ਤ ਬੰਦ ਹੈ। ਬ੍ਰਾਊਜ਼ਰ ਦੀ ਸੈਟਿੰਗ ਵਿੱਚ ਇਜਾਜ਼ਤ ਦਿਓ, ਜਾਂ ਸਵਾਲ ਲਿਖੋ।",
        "mr": "माइकची परवानगी बंद आहे. ब्राउझरच्या सेटिंगमध्ये परवानगी द्या, किंवा प्रश्न लिहा.",
    },
    "web_mic_missing": {
        "en": "No microphone was found on this device. Please type your question.",
        "hi": "इस डिवाइस में माइक नहीं मिला। कृपया सवाल लिखिए।",
        "pa": "ਇਸ ਡਿਵਾਈਸ 'ਤੇ ਮਾਈਕ ਨਹੀਂ ਮਿਲਿਆ। ਕਿਰਪਾ ਕਰਕੇ ਸਵਾਲ ਲਿਖੋ।",
        "mr": "या उपकरणावर माइक सापडला नाही. कृपया प्रश्न लिहा.",
    },
    "web_too_short": {
        "en": "That was too short — please speak your full question.",
        "hi": "यह बहुत छोटा था — कृपया पूरा सवाल बोलिए।",
        "pa": "ਇਹ ਬਹੁਤ ਛੋਟਾ ਸੀ — ਕਿਰਪਾ ਕਰਕੇ ਪੂਰਾ ਸਵਾਲ ਬੋਲੋ।",
        "mr": "हे खूप लहान होते — कृपया पूर्ण प्रश्न बोला.",
    },
    "web_offline": {
        "en": "You're offline. Answers need the internet.",
        "hi": "आप ऑफ़लाइन हैं। जवाब के लिए इंटरनेट चाहिए।",
        "pa": "ਤੁਸੀਂ ਆਫ਼ਲਾਈਨ ਹੋ। ਜਵਾਬ ਲਈ ਇੰਟਰਨੈੱਟ ਚਾਹੀਦਾ ਹੈ।",
        "mr": "तुम्ही ऑफलाइन आहात. उत्तरासाठी इंटरनेट हवे.",
    },
    "web_waking": {
        "en": "Waking up the assistant — the first answer can take up to a minute.",
        "hi": "सहायक तैयार हो रहा है — पहले जवाब में एक मिनट तक लग सकता है।",
        "pa": "ਸਹਾਇਕ ਤਿਆਰ ਹੋ ਰਿਹਾ ਹੈ — ਪਹਿਲੇ ਜਵਾਬ ਵਿੱਚ ਇੱਕ ਮਿੰਟ ਤੱਕ ਲੱਗ ਸਕਦਾ ਹੈ।",
        "mr": "सहाय्यक तयार होत आहे — पहिल्या उत्तराला एक मिनिट लागू शकतो.",
    },
    "web_error": {
        "en": "Something went wrong. Please try again.",
        "hi": "कुछ गड़बड़ हो गई। कृपया फिर से कोशिश करें।",
        "pa": "ਕੁਝ ਗੜਬੜ ਹੋ ਗਈ। ਕਿਰਪਾ ਕਰਕੇ ਦੁਬਾਰਾ ਕੋਸ਼ਿਸ਼ ਕਰੋ।",
        "mr": "काहीतरी चुकले. कृपया पुन्हा प्रयत्न करा.",
    },
    "web_gps_failed": {
        "en": "Could not get your location. Please type your village.",
        "hi": "आपकी लोकेशन नहीं मिल पाई। कृपया गाँव का नाम लिखिए।",
        "pa": "ਤੁਹਾਡੀ ਲੋਕੇਸ਼ਨ ਨਹੀਂ ਮਿਲੀ। ਕਿਰਪਾ ਕਰਕੇ ਪਿੰਡ ਦਾ ਨਾਮ ਲਿਖੋ।",
        "mr": "तुमचे ठिकाण मिळाले नाही. कृपया गावाचे नाव लिहा.",
    },
    "web_consent": {
        "en": "To answer you, your question and voice are sent to our AI service.",
        "hi": "जवाब देने के लिए आपका सवाल और आवाज़ हमारी AI सेवा को भेजे जाते हैं।",
        "pa": "ਜਵਾਬ ਦੇਣ ਲਈ ਤੁਹਾਡਾ ਸਵਾਲ ਅਤੇ ਆਵਾਜ਼ ਸਾਡੀ AI ਸੇਵਾ ਨੂੰ ਭੇਜੇ ਜਾਂਦੇ ਹਨ।",
        "mr": "उत्तर देण्यासाठी तुमचा प्रश्न आणि आवाज आमच्या AI सेवेला पाठवला जातो.",
    },
    "web_privacy": {"en": "Privacy", "hi": "गोपनीयता", "pa": "ਪਰਦੇਦਾਰੀ", "mr": "गोपनीयता"},
    "web_terms": {"en": "Terms", "hi": "शर्तें", "pa": "ਸ਼ਰਤਾਂ", "mr": "अटी"},
    "web_days": {"en": "days", "hi": "दिन", "pa": "ਦਿਨ", "mr": "दिवस"},
    "web_day_of": {  # {days} of {total}
        "en": "Day {days} of {total}", "hi": "{total} में से दिन {days}",
        "pa": "{total} ਵਿੱਚੋਂ ਦਿਨ {days}", "mr": "{total} पैकी दिवस {days}",
    },
    "web_now": {"en": "Now", "hi": "अभी", "pa": "ਹੁਣ", "mr": "आत्ता"},
    "web_humidity": {"en": "Humidity", "hi": "नमी", "pa": "ਨਮੀ", "mr": "आर्द्रता"},
    "web_wind": {"en": "Wind", "hi": "हवा", "pa": "ਹਵਾ", "mr": "वारा"},
    "web_rain": {"en": "Rain", "hi": "बारिश", "pa": "ਮੀਂਹ", "mr": "पाऊस"},
    "web_source": {"en": "Source", "hi": "स्रोत", "pa": "ਸਰੋਤ", "mr": "स्रोत"},
    "web_powered": {
        "en": "Answers come only from a crop guide, live weather and official scheme documents.",
        "hi": "जवाब सिर्फ़ फसल गाइड, ताज़ा मौसम और सरकारी योजना के दस्तावेज़ों से आते हैं।",
        "pa": "ਜਵਾਬ ਸਿਰਫ਼ ਫ਼ਸਲ ਗਾਈਡ, ਤਾਜ਼ਾ ਮੌਸਮ ਅਤੇ ਸਰਕਾਰੀ ਸਕੀਮ ਦੇ ਦਸਤਾਵੇਜ਼ਾਂ ਤੋਂ ਆਉਂਦੇ ਹਨ।",
        "mr": "उत्तरे फक्त पीक मार्गदर्शक, ताजे हवामान आणि सरकारी योजनांच्या कागदपत्रांतून येतात.",
    },
}

for _code, _loc in locales.extra().items():
    for _key, _text in _loc["strings"].items():
        STRINGS[_key][_code] = _text
    for _names in LANG_NAMES.values():
        _names[_code] = _loc["name"]
for _code, _loc in locales.extra().items():
    LANG_NAMES[_code] = {**LANG_NAMES["en"], _code: _loc["native"]}

# Crop names as a farmer says them, per language (from the crop guides).
CROP_NAMES = knowledge.crop_names()

_AND = {"en": "and", "hi": "और", "pa": "ਅਤੇ", "mr": "आणि",
        **{code: loc["and"] for code, loc in locales.extra().items()}}


def spoken_list(items: list[str], lang: str) -> str:
    """'a, b and c' in the given language."""
    if len(items) < 2:
        return "".join(items)
    return f"{', '.join(items[:-1])} {_AND[lang]} {items[-1]}"


# The lists inside the messages come from the knowledge base, so a new crop
# guide or scheme document shows up in them without touching this file.
for _lang in LANG_CODES:
    _fill = {
        "{count}": str(len(CROP_NAMES)),
        "{crops}": spoken_list([names[_lang] for names in CROP_NAMES.values()], _lang),
        "{schemes}": spoken_list(knowledge.scheme_names(_lang), _lang),
    }
    for _key in ("help_crop", "ask_unsupported_crop", "ask_scheme_unknown"):
        for _token, _value in _fill.items():
            STRINGS[_key][_lang] = STRINGS[_key][_lang].replace(_token, _value)

# Spoken-question prompts shown under "Or say it aloud", per chosen language.
SPOKEN_EXAMPLES = {
    "en": [
        "My onion crop is 45 days old — what care does it need?",
        "Will it rain in Ludhiana this week?",
        "What documents do I need for a Kisan Credit Card?",
        "There are insects on my cotton plants.",
    ],
    "hi": [
        "मेरी गेहूं 40 दिन की है, क्या खाद डालूं?",
        "पुणे में कल बारिश होगी क्या? धान की सिंचाई करूं?",
        "PM किसान योजना के लिए कैसे आवेदन करें?",
        "मेरे टमाटर की पत्तियां पीली हो रही हैं, क्या करूं?",
    ],
    "pa": [
        "ਮੇਰੀ ਕਣਕ 40 ਦਿਨ ਦੀ ਹੈ, ਕਿਹੜੀ ਖਾਦ ਪਾਵਾਂ?",
        "ਕੀ ਮੈਂ ਅੱਜ ਲੁਧਿਆਣਾ ਵਿੱਚ ਛਿੜਕਾਅ ਕਰ ਸਕਦਾ ਹਾਂ?",
        "ਕਿਸਾਨ ਕ੍ਰੈਡਿਟ ਕਾਰਡ ਲਈ ਕਿਵੇਂ ਅਪਲਾਈ ਕਰਨਾ ਹੈ?",
        "ਮੇਰੇ ਝੋਨੇ ਵਿੱਚ ਕੀੜੇ ਲੱਗ ਗਏ ਹਨ।",
    ],
    "mr": [
        "माझ्या कापसाला 40 दिवस झाले, कोणते खत द्यावे?",
        "नाशिकमध्ये आज फवारणी करू शकतो का?",
        "पीएम किसान योजनेसाठी कोणती कागदपत्रे लागतात?",
        "माझ्या कांद्याची पाने पिवळी पडत आहेत.",
    ],
    **{code: loc["examples"] for code, loc in locales.extra().items()},
}


def normalize_lang(lang: str | None) -> str:
    return lang if lang in LANG_CODES else DEFAULT_LANG


def t(key: str, lang: str | None, **kwargs) -> str:
    """Translated string for `key`, falling back to English."""
    entry = STRINGS[key]
    text = entry.get(normalize_lang(lang)) or entry[DEFAULT_LANG]
    return text.format(**kwargs) if kwargs else text


def lang_name(code: str, ui_lang: str | None) -> str:
    """Name of language `code`, written in the UI language."""
    names = LANG_NAMES[normalize_lang(ui_lang)]
    return names.get(code, names[DEFAULT_LANG])


def crop_label(crop: str, lang: str | None) -> str:
    """A knowledge-base crop's name in the chosen language."""
    names = CROP_NAMES.get(crop)
    return names[normalize_lang(lang)] if names else crop
