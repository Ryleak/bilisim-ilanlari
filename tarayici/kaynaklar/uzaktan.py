"""Himalayas açık API'si: Türkiye'den başvurulabilen yarı zamanlı ve sözleşmeli uzaktan işler. Bağlantı kaynağa geri verilir."""
import re
from datetime import datetime, timedelta, timezone
from urllib.parse import urlencode
from ..ag import getir_json
from ..metin import temiz, sade
from ..puan import rol_bul
AD, TUR, URL = "Himalayas (uzaktan ek iş)", "ekis", "https://himalayas.app/jobs/countries/turkey"
API = "https://himalayas.app/jobs/api/search?"
ARAMA = ("cyber security", "vulnerability", "security auditor", "java", "devops", "system administrator", "network engineer", "AI trainer coding", "AI training software engineer", "turkish AI")
TR = timezone(timedelta(hours=3))
# Kartta Türkiye yazsa da metin başka ülkede oturmayı şart koşuyorsa alınmaz
BASKA_ULKE = r"(?:must (?:be|reside|live)|only (?:open|available|accepting)|(?:are|be) (?:based|located|residing)|authori[sz]ed to work)[^.\n]{0,60}\b(?:in|to) (?:the )?(?:u\.?s\.?a?\b|united states|canada|u\.?k\.?\b|united kingdom|india|philippines|european union|eu\b|latin america|latam)"
BASLIK_DISI = r"\bintern\b|voice actor|translator|translation|attorney|teacher|\bphd\b|philippines|onsite|on-site"


def ucret(x):
    a, b, p = x.get("minSalary"), x.get("maxSalary"), x.get("currency")
    if not (a or b) or not p:
        return None
    s = "-".join(dict.fromkeys(f"{int(n):,}".replace(",", ".") for n in (a, b) if n))
    d = {"hourly": "Saatte", "daily": "Günde", "weekly": "Haftada", "monthly": "Ayda", "annual": "Yılda"}.get(x.get("salaryPeriod"))
    return f"{d} {s} {p}" if d else None


def uygun(x, metin):
    b = sade(x["title"])
    if x.get("employmentType") not in ("Contractor", "Part Time") or re.search(BASLIK_DISI, b):
        return False
    ulke = x.get("locationRestrictions") or []
    if ulke and "Turkey" not in ulke:
        return False
    return rol_bul(x["title"])[0] >= 14 and not re.search(BASKA_ULKE, metin, re.I)


def tara(onbellek):
    for q in ARAMA:
        d = getir_json(API + urlencode(dict(q=q, country="TR", employment_type="Contractor,Part Time")))
        for x in d["jobs"]:
            m = temiz(x.get("description") or "")
            if not uygun(x, m):
                continue
            g = lambda s: s and datetime.fromtimestamp(s, TR).date().isoformat()
            yield dict(anahtar="himalayas:" + x["guid"].split("/companies/")[-1][:150], kurum=x["companyName"], baslik=temiz(x["title"]), konum="Uzaktan", url=x["guid"],
                       maas=ucret(x), ekis=True, bas=g(x.get("pubDate")), bit=g(x.get("expiryDate")), metin=m[:12000],
                       etiketler=["Yarı zamanlı" if x["employmentType"] == "Part Time" else "Sözleşmeli"])
