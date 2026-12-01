"""Eligibility test — "Which schemes can I get?"

  1. The rules, on farmer profiles that each scheme document describes: a
     small owner in Maharashtra, a tenant in Punjab, a large owner, a family
     with a government pension, a farmer over 40, a landless labourer.
  2. Every scheme, for every possible set of answers, gets a status, a
     benefit line and reasons in all four languages — no missing text.
  3. The papers to keep ready follow the state and the kind of land.
  4. The API: /api/eligibility answers, refuses incomplete answers politely,
     and /api/config carries the questions.
  5. "Which schemes can I get?" in any language opens the checker; a question
     about one named scheme ("Am I eligible for PM-KISAN?") still gets the
     scheme's own document.

Usage (from project root, venv active):
    python scripts/test_eligibility.py
"""
import itertools
import os
import sys
from pathlib import Path

os.environ["GROQ_API_KEY"] = ""
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from app.utils.logging import enable_utf8_console
enable_utf8_console()

import logging
logging.disable(logging.WARNING)

from app import knowledge
from app.agents.clarify import plan_request
from app.agents.understanding import understand_with_rules
from app.tools.eligibility import QUESTIONS, check, clean
from app.ui.i18n import t

_failures = 0
_total = 0


def ok(label: str, passed: bool, detail: str = "") -> None:
    global _failures, _total
    _total += 1
    _failures += 0 if passed else 1
    print(f"[{'PASS' if passed else 'FAIL'}] {label}" + (f"  ({detail})" if detail and not passed else ""))


def levels(**answers) -> dict:
    base = {"state": "other", "land": "own", "size": "small", "age": "young", "tax": "no"}
    result = check({**base, **answers}, "en")
    return {r["id"]: r["level"] for r in result["schemes"]}


def main() -> None:
    print("=" * 64 + "\n1. Farmer profiles\n" + "=" * 64)
    lv = levels(state="mh")
    ok("small owner, 35, Maharashtra → PM-KISAN, Namo Shetkari, pension, all but stubble",
       lv["pm_kisan"] == lv["namo_shetkari"] == lv["pm_kmy"] == "yes" and lv["crop_residue"] == "no"
       and sum(v == "yes" for v in lv.values()) == 9, str(lv))
    lv = levels(state="pb", land="lease", age="middle")
    ok("tenant in Punjab → insurance, KCC, stubble machines yes; PM-KISAN no; solar & drip 'check first'",
       lv["pmfby"] == lv["kcc"] == lv["crop_residue"] == "yes" and lv["pm_kisan"] == "no"
       and lv["pm_kusum"] == lv["pmksy"] == "maybe" and lv["namo_shetkari"] == "no", str(lv))
    lv = levels(size="large")
    ok("owner of more than 5 acres → no pension scheme (small farmers only), PM-KISAN yes",
       lv["pm_kmy"] == "no" and lv["pm_kisan"] == "yes", str(lv))
    res = check({"state": "other", "land": "own", "size": "large", "age": "young", "tax": "no"}, "en")
    drip = next(r for r in res["schemes"] if r["id"] == "pmksy")
    ok("…and the drip subsidy shown is 45%, not 55%", "45%" in " ".join(drip["reasons"]), str(drip))
    lv = levels(tax="yes", state="mh")
    ok("family with a government pension → no PM-KISAN, so no Namo Shetkari either",
       lv["pm_kisan"] == lv["namo_shetkari"] == lv["pm_kmy"] == "no" and lv["pmfby"] == "yes", str(lv))
    lv = levels(age="middle")
    ok("farmer aged 41–60 → too late to join the pension scheme", lv["pm_kmy"] == "no", str(lv))
    lv = levels(land="none", state="up")
    ok("no farmland → KCC and e-NAM 'check first', land schemes no, nothing 'yes'",
       lv["kcc"] == lv["e_nam"] == "maybe" and lv["pm_kisan"] == lv["pmfby"] == lv["crop_residue"] == "no"
       and "yes" not in lv.values(), str(lv))
    res = check({"state": "mh", "land": "own", "size": "small", "age": "young", "tax": "no"}, "hi")
    order = [r["level"] for r in res["schemes"]]
    ok("schemes you can get come first, 'not for you' last", order == sorted(order, key=["yes", "maybe", "no"].index))
    ok("the summary counts them", res["summary"] == t("el_summary", "hi", count=res["count"]))

    print("\n" + "=" * 64 + "\n2. Every answer combination, in every language\n" + "=" * 64)
    combos, missing = 0, []
    for values in itertools.product(*QUESTIONS.values()):
        answers = dict(zip(QUESTIONS, values))
        for lang in ("en", "hi", "pa", "mr"):
            res = check(answers, lang)
            combos += 1
            for r in res["schemes"]:
                text = " ".join([r["name"], r["status"], r["benefit"], r["where"], *r["reasons"]])
                if not r["benefit"] or "{" in text or (lang != "en" and r["status"] == t(f"el_{r['level']}", "en")):
                    missing.append((lang, r["id"]))
    ok(f"{combos} answer sets × 10 schemes: status, benefit and reasons complete", not missing,
       str(missing[:5]))
    ok("every scheme has a benefit line and where to apply",
       all(s.get("benefit") and s.get("apply") for s in knowledge.schemes().values()))
    ok("a question in every language for every answer",
       all(t(f"el_q_{k}", lang) and all(t(f"el_a_{k}_{c}", lang) for c in v)
           for k, v in QUESTIONS.items() for lang in ("en", "hi", "pa", "mr")))
    ok("incomplete answers are refused", clean({"state": "mh"}) is None and check({"state": "mh"}, "en") is None)
    ok("land size is not needed without land", clean({"state": "mh", "land": "none", "age": "young",
                                                      "tax": "no"}) is not None)

    print("\n" + "=" * 64 + "\n3. Papers to keep ready\n" + "=" * 64)
    docs = check({"state": "mh", "land": "own", "size": "small", "age": "young", "tax": "no"}, "mr")["documents"]
    ok("Maharashtra owner, in Marathi → सातबारा (7/12), no lease paper",
       any("सातबारा" in d for d in docs) and not any(t("el_doc_lease", "mr") == d for d in docs), str(docs))
    docs = check({"state": "pb", "land": "lease", "size": "small", "age": "young", "tax": "no"}, "pa")["documents"]
    ok("Punjab tenant, in Punjabi → jamabandi (fard) and the lease agreement",
       any("ਜਮ੍ਹਾਂਬੰਦੀ" in d for d in docs) and t("el_doc_lease", "pa") in docs, str(docs))
    docs = check({"state": "up", "land": "none", "age": "young", "tax": "no"}, "hi")["documents"]
    ok("no land → no land record asked for", not any("खतौनी" in d for d in docs), str(docs))

    print("\n" + "=" * 64 + "\n4. The API\n" + "=" * 64)
    from fastapi.testclient import TestClient
    from app.web.server import create_app
    client = TestClient(create_app(with_classic=False))
    r = client.post("/api/eligibility", json={"lang": "hi", "answers": {
        "state": "mh", "land": "own", "size": "small", "age": "young", "tax": "no"}})
    body = r.json()
    ok("POST /api/eligibility → schemes in Hindi + papers + text to share",
       r.status_code == 200 and len(body["schemes"]) == 10 and body["documents"] and body["share_text"]
       and body["schemes"][0]["status"] == t("el_yes", "hi"), str(body)[:200])
    r = client.post("/api/eligibility", json={"lang": "pa", "answers": {"state": "mh"}})
    ok("incomplete answers → 400 with a Punjabi message",
       r.status_code == 400 and r.json()["error"] == t("web_error", "pa"), r.text[:120])
    r = client.post("/api/eligibility", json={"lang": "en", "answers": {
        "state": "<script>", "land": "own", "size": "small", "age": "young", "tax": "no"}})
    ok("unknown answers are refused, not echoed", r.status_code == 400)
    cfg = client.get("/api/config").json()
    ok("/api/config carries the questions and answers", cfg["eligibility"]["land"] == ["own", "lease", "none"])

    print("\n" + "=" * 64 + "\n5. Asked in chat\n" + "=" * 64)
    for text, lang in (("Which schemes can I get?", "en"), ("मुझे कौन सी योजनाएँ मिल सकती हैं?", "hi"),
                       ("ਮੈਂ ਕਿਹੜੀਆਂ ਸਕੀਮਾਂ ਲਈ ਯੋਗ ਹਾਂ?", "pa"), ("मला कोणत्या योजना मिळू शकतात?", "mr"),
                       ("What government schemes are there for farmers?", "en")):
        plan = plan_request(understand_with_rules(text, lang=lang), lang)
        ok(f"[{lang}] {text[:40]} → open the checker", plan.offer == "eligibility"
           and plan.reply == t("el_offer", lang), f"offer={plan.offer} reply={plan.reply}")
    for text in ("Am I eligible for PM-KISAN?", "Which documents for Kisan Credit Card?"):
        u = understand_with_rules(text, lang="en")
        plan = plan_request(u, "en")
        ok(f"{text} → that scheme's document, not the checker",
           plan.offer is None and plan.run_scheme and u.scheme in ("pm_kisan", "kcc"), u.summary())

    print("\n" + "=" * 64)
    print(f"Result: {_total - _failures}/{_total} checks passed — "
          f"{'ALL PASSED' if _failures == 0 else f'{_failures} FAILED'}")
    sys.exit(0 if _failures == 0 else 1)


if __name__ == "__main__":
    main()
