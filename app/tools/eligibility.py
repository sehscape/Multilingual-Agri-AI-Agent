"""Which schemes can I get? — a few one-tap answers → every scheme, checked.

The farmer answers five questions (state, land, land size, age, and whether
the family pays income tax or has a government job or pension). Each scheme
then comes back as "yes", "check first" or "not for you", with the reason,
what it gives, where to apply and the papers to keep ready.

The rules follow the scheme documents in data/schemes/raw/:
  PM-KISAN        landholding family; no income-tax payer, government
                  employee or pensioner
  Namo Shetkari   PM-KISAN beneficiaries in Maharashtra
  PMFBY           owners and tenants/sharecroppers growing notified crops
  KCC             owners, tenants, sharecroppers (also fish and animal farmers)
  Soil Health     every farmer
  PM-KUSUM        a farm with a water source (tenants need the owner's consent)
  PMKSY           owners; tenants with a lease of 7+ years; 55% / 45% subsidy
  PM-KMY          up to 2 ha, joining at 18–40, not a taxpayer or in EPFO/NPS
  e-NAM           anyone with produce to sell
  CRM             farmers in Punjab, Haryana, Uttar Pradesh and Delhi

It is a guide, not a decision: every result points to the official place to
apply, where the final check is made.
"""
from __future__ import annotations

from typing import Optional

from app import knowledge, locales

QUESTIONS = {   # question → its answers, in the order they are asked
    "state": ("mh", "pb", "hr", "up", "dl", "other"),
    "land": ("own", "lease", "none"),
    "size": ("small", "large"),
    "age": ("young", "middle", "senior"),
    "tax": ("no", "yes"),
}
_CRM_STATES = {"pb", "hr", "up", "dl"}
_LEVELS = ("yes", "maybe", "no")

# The land record each state's offices ask for.
_LAND_RECORD = {
    "mh": {"en": "7/12 extract (satbara)", "hi": "सातबारा (7/12) उतारा", "pa": "ਸਤਬਾਰਾ (7/12)",
           "mr": "सातबारा (7/12) उतारा"},
    "pb": {"en": "jamabandi (fard)", "hi": "जमाबंदी (फ़र्द)", "pa": "ਜਮ੍ਹਾਂਬੰਦੀ (ਫ਼ਰਦ)", "mr": "जमाबंदी (फर्द)"},
    "other": {"en": "khatauni / khasra", "hi": "खतौनी / खसरा", "pa": "ਖਤੌਨੀ / ਖਸਰਾ", "mr": "खतौनी / खसरा"},
}
_LAND_RECORD["hr"] = _LAND_RECORD["pb"]
for _code, _loc in locales.extra().items():   # the paper's name in that language's own state
    _LAND_RECORD["other"][_code] = _loc["land_record"]


def clean(answers: dict) -> Optional[dict]:
    """The farmer's answers, checked; None if any is missing or unknown.
    Land size is not asked of a farmer without land."""
    out = {}
    for key, choices in QUESTIONS.items():
        value = (answers or {}).get(key)
        if key == "size" and (answers or {}).get("land") == "none":
            value = value if value in choices else "small"
        if value not in choices:
            return None
        out[key] = value
    return out


def _check(sid: str, a: dict) -> tuple[str, list[str]]:
    """(level, reason codes) for one scheme."""
    owner, tenant, landless = a["land"] == "own", a["land"] == "lease", a["land"] == "none"
    farmer = owner or tenant
    if sid == "pm_kisan":
        if not owner:
            return "no", ["need_own_land"]
        return ("no", ["taxpayer"]) if a["tax"] == "yes" else ("yes", [])
    if sid == "namo_shetkari":
        if a["state"] != "mh":
            return "no", ["only_mh"]
        return ("yes", ["with_pmkisan"]) if _check("pm_kisan", a)[0] == "yes" else ("no", ["needs_pmkisan"])
    if sid == "pmfby":
        return ("yes", ["tenant_ok"] if tenant else []) if farmer else ("no", ["need_land"])
    if sid == "kcc":
        return ("yes", ["tenant_ok"] if tenant else []) if farmer else ("maybe", ["kcc_allied"])
    if sid == "soil_health_card":
        return ("yes", []) if farmer else ("no", ["need_land"])
    if sid == "pm_kusum":
        if landless:
            return "no", ["need_land"]
        return ("yes", ["water"]) if owner else ("maybe", ["owner_consent"])
    if sid == "pmksy":
        if landless:
            return "no", ["need_land"]
        share = "subsidy_55" if a["size"] == "small" else "subsidy_45"
        return ("yes", [share]) if owner else ("maybe", ["lease7", share])
    if sid == "pm_kmy":
        if not owner:
            return "no", ["need_own_land"]
        if a["size"] != "small":
            return "no", ["small_only"]
        if a["age"] != "young":
            return "no", ["age_40"]
        if a["tax"] == "yes":
            return "no", ["taxpayer_pension"]
        return "yes", ["contribution"]
    if sid == "e_nam":
        return ("yes", []) if farmer else ("maybe", ["produce"])
    if sid == "crop_residue":
        if a["state"] not in _CRM_STATES:
            return "no", ["only_crm_states"]
        return ("yes", []) if farmer else ("no", ["need_land"])
    return "maybe", []


def check(answers: dict, lang: str) -> Optional[dict]:
    """Every scheme for these answers, in the farmer's language — the ones
    they can get first. None if the answers are incomplete."""
    from app.ui.i18n import normalize_lang, t
    a = clean(answers)
    if a is None:
        return None
    lang = normalize_lang(lang)
    rows = []
    for sid, s in knowledge.schemes().items():
        level, reasons = _check(sid, a)
        rows.append({
            "id": sid, "level": level, "status": t(f"el_{level}", lang),
            "name": s["names"].get(lang) or s["names"]["en"],
            "benefit": (s.get("benefit") or {}).get(lang) or (s.get("benefit") or {}).get("en", ""),
            "reasons": [t(f"el_r_{code}", lang) for code in reasons],
            "where": t(f"el_where_{s['apply']}", lang) if level != "no" else "",
            "ask": t("el_ask_template", lang, scheme=s["names"].get(lang) or s["names"]["en"]),
            "order": s.get("order", 99),
        })
    rows.sort(key=lambda r: (_LEVELS.index(r["level"]), r["order"]))
    count = sum(r["level"] == "yes" for r in rows)
    docs = [t("el_doc_aadhaar", lang), t("el_doc_bank", lang), t("el_doc_mobile", lang)]
    if a["land"] != "none":
        record = _LAND_RECORD.get(a["state"], _LAND_RECORD["other"])
        record = record.get(lang) or record["en"]
        docs.append(t("el_doc_land", lang, record=record))
    if a["land"] == "lease":
        docs.append(t("el_doc_lease", lang))
    docs.append(t("el_doc_photo", lang))
    return {"answers": a, "count": count, "summary": t("el_summary", lang, count=count),
            "schemes": rows, "documents": docs}


def summary_text(result: dict) -> str:
    """The result as plain text — for copying and sharing on WhatsApp."""
    lines = [result["summary"], ""]
    for r in result["schemes"]:
        if r["level"] == "no":
            continue
        lines.append(f"• {r['name']} — {r['status']}: {r['benefit']}")
        lines += [f"  {reason}" for reason in r["reasons"]]
        if r["where"]:
            lines.append(f"  {r['where']}")
    lines += ["", " · ".join(result["documents"])]
    return "\n".join(lines)
