"""Avrupa özel sektörü. Yalnız ilan metni vize ya da taşınma desteği söyleyen bilişim ilanları alınır."""
import re
from datetime import date
from ..ag import getir_json
from ..metin import temiz, sade
from ..puan import rol_bul
AD, TUR, URL = "Arbeitnow (vize destekli)", "yurtdisi", "https://www.arbeitnow.com/"
YOK = r"(?:\bnot?\b|unable|can.?t|cannot|without|n.t|unfortunately)[^.\n]{0,70}(?:visa|sponsor|relocation)|authori[sz]ed to work|(?:already|valid)[^.\n]{0,40}(?:work permit|right to work|visa)|residency in \w+ is required"
VIZE = r"[^.\n]{0,80}(?:visa (?:sponsorship|support|assistance)|sponsor(?:ing)?[^.\n]{0,30}(?:visa|candidates)|(?:offer|provide|support)[^.\n]{0,40}\bvisas?\b)[^.\n]{0,80}"
TASIN = r"[^.\n]{0,80}relocation (?:support|assistance|package|bonus|budget|allowance|help)[^.\n]{0,80}"


def destek(metin):
    if re.search(YOK, metin, re.I):
        return None
    m = re.search(VIZE, metin, re.I)
    if m:
        return "vize", m[0].strip()
    m = re.search(TASIN, metin, re.I)
    return ("tasinma", m[0].strip()) if m else None


def maas(metin):
    m = re.search(r"([€£]|CHF|EUR)\s?(\d{2,3})[.,]?(?:000|k)\s*(?:-|–|—|to)\s*(?:[€£]|CHF|EUR)?\s?(\d{2,3})[.,]?(?:000|k)", metin, re.I)
    return f"Yılda {m[2]}.000-{m[3]}.000 {({'€': 'EUR', '£': 'GBP'}).get(m[1], m[1].upper())}" if m else None


def tara(onbellek):
    for s in range(1, 5):
        d = getir_json(f"https://www.arbeitnow.com/api/job-board-api?page={s}")["data"]
        if not d:
            break
        for x in d:
            if rol_bul(x["title"])[0] < 18 or re.search(r"\b(?:intern|internship|werkstudent|praktik)", sade(x["title"])):
                continue
            m = temiz(temiz(x["description"]))
            v = destek(m)
            if v:
                yield dict(anahtar="arbeitnow:" + x["slug"][:150], kurum=x["company_name"], baslik=x["title"], konum=x["location"] or None, url=x["url"], vize=v, maas=maas(m),
                           bas=date.fromtimestamp(x["created_at"]).isoformat(), etiketler=x.get("tags") or [], metin=m[:12000])
