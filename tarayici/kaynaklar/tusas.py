import re
from datetime import date
from ..ag import getir
from ..metin import temiz
AD, TUR, URL = "TUSAŞ", "savunma", "https://kariyer.tusas.com/acik-pozisyonlarimiz"
AY = {a: i for i, a in enumerate("Oca Şub Mar Nis May Haz Tem Ağu Eyl Eki Kas Ara".split(), 1)}


def tara(onbellek):
    linkler = list(dict.fromkeys(re.findall(r'href="(https://kariyer\.tusas\.com/ilan-detay/[^"]+)"', getir(URL))))
    if not linkler:
        raise ValueError("Sayfa düzeni değişmiş, ilan bulunamadı")
    for u in linkler:
        h = getir(u)
        m = re.search(r"(?s)<h1[^>]*>(.*?)</h1>", h)
        t = temiz(h)
        baslik = temiz(m[1]) if m else u.rsplit("/", 1)[1].replace("-", " ").title()
        s = re.search(r"Son başvuru\s*([A-ZŞ][a-zğ]{2}),?\s*(\d{1,2})\s*(\d{4})", t)
        bit = date(int(s[3]), AY[s[1]], int(s[2])).isoformat() if s and s[1] in AY else None
        i = s.start() if s else 0
        konum = re.search(r"\b(Ankara|Kocaeli|İstanbul|Eskişehir)\b", t[max(0, i - 200):i])
        yield dict(anahtar="tusas:" + u.rsplit("/", 1)[1], kurum="TUSAŞ", baslik=baslik, konum=konum and konum[1], bit=bit, url=u, metin=t[i:i + 7000])
