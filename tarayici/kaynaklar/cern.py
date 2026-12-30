import re
from datetime import datetime
from ..ag import getir
from ..metin import temiz
from ..puan import rol_bul
AD, TUR, URL = "CERN", "uluslararasi", "https://careers.cern/jobs/"


def tara(onbellek):
    t = getir(URL)
    r = re.findall(r'(?s)href="(https://careers\.cern/jobs/([a-z0-9\-]+)/)">\s*<div class="job-offer-teaser__top">\s*<h3>(.*?)</h3>', t)
    if not r:
        raise ValueError("Sayfa düzeni değişmiş, ilan bulunamadı")
    for u, kod, b in dict.fromkeys(r):
        i = dict(anahtar="cern:" + kod, kurum="CERN", baslik=temiz(b), konum="Cenevre, İsviçre", url=u)
        e = onbellek.get(i["anahtar"]) or {}
        if e.get("metin"):
            i.update({k: e.get(k) for k in ("metin", "maas", "bit")})
        elif rol_bul(i["baslik"])[0] >= 18:
            m = temiz(getir(u))
            s = re.search(r"net entry-salary of ([\d'’ ]+) Swiss Francs per month", m)
            if s:
                i["maas"] = f"Ayda en az net {int(re.sub(r'\D', '', s[1])):,} CHF".replace(",", ".")
            d = re.search(r"(\d{1,2})[/.](\d{1,2})[/.](20\d\d)[^\n]{0,40}\(Geneva", m) or re.search(r"(\d{1,2}) ([A-Z][a-z]+) (20\d\d)[^\n]{0,40}\(Geneva", m)
            if d:
                i["bit"] = (f"{d[3]}-{int(d[2]):02}-{int(d[1]):02}" if d[2].isdigit() else datetime.strptime(f"{d[1]} {d[2][:3]} {d[3]}", "%d %b %Y").date().isoformat())
            b0 = m.find("What you'll do")
            i["metin"] = m[max(0, b0):][:14000]
        yield i
