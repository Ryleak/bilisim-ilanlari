"""NATO kurumları (NCIA, SHAPE, IS, CMRE...). İlanlar yalnız üye ülke vatandaşlarına açık; Türkiye üye."""
import re
from datetime import datetime
from urllib.parse import unquote
from ..ag import getir
from ..metin import temiz
from ..puan import rol_bul
AD, TUR, URL = "NATO", "uluslararasi", "https://nato.taleo.net/careersection/2/jobsearch.ftl?lang=en"
DETAY = "https://nato.taleo.net/careersection/2/jobdetail.ftl?lang=en&job="
_AY = {a: i for i, a in enumerate("Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split(), 1)}


def _dizi(t, ad):
    """Taleo sayfaya veriyi fillList('ad', ..., ['a','b',...]) diye gömer."""
    i = t.find(f"fillList('{ad}'")
    if i < 0:
        raise ValueError("Sayfa düzeni değişmiş, ilan verisi bulunamadı")
    i = t.index("[", i)
    return [unquote(x.replace("\\'", "'").replace("\\\\", "\\")) for x in re.findall(r"'((?:[^'\\]|\\.)*)'", t[i:t.find("])", i)])]


def _tarih(s):
    m = re.match(r"(\d\d)-(\w{3})-(\d{4})", s)
    return f"{m[3]}-{_AY[m[2]]:02}-{m[1]}"


def liste(t):
    d = _dizi(t, "requisitionListInterface")
    for k, x in enumerate(d):
        if k >= 15 and re.match(r"\d\d-[A-Z][a-z]{2}-\d{4}, ", x):
            yield dict(anahtar=f"nato:{d[k - 7]}", kurum=re.sub(r"^NATO Communications and Information Agency.*", "NATO NCIA", d[k + 1]), baslik=d[k - 15].strip(),
                       konum=d[k - 6].replace("-", ", ", 1), bit=_tarih(x), derece=d[k + 2] or None, no=d[k - 14], url=DETAY + d[k - 7])


def detay(t):
    d = _dizi(t, "requisitionDescriptionInterface")
    para = next((n for n, x in enumerate(d) if x.startswith("Euro (") or re.search(r"\([A-Z]{3}\)$", x) and re.fullmatch(r"[\d,.]+", d[n - 1])), None)
    maas = None
    if para and re.fullmatch(r"[\d,.]+", d[para - 1]) and d[para + 1] == "Monthly":
        maas = f"Ayda {float(d[para - 1].replace(',', '')):,.0f} {d[para][-4:-1]}".replace(",", ".")
    metin = "\n".join(dict.fromkeys(temiz(x.replace("!*!", "")) for x in d if len(x) > 300))
    return maas, metin[:14000]


def tara(onbellek):
    ilanlar = list(liste(getir(URL + "&dropListSize=100")))
    if not ilanlar:
        raise ValueError("Sayfa düzeni değişmiş, ilan bulunamadı")
    for i in ilanlar:
        e = onbellek.get(i["anahtar"]) or {}
        if e.get("metin"):
            i.update(metin=e["metin"], maas=e.get("maas"))
        elif rol_bul(i["baslik"])[0] >= 18:
            try:
                i["maas"], i["metin"] = detay(getir(DETAY + i["anahtar"][5:]))
            except (OSError, ValueError) as h:
                i["uyari"] = f"Ayrıntı okunamadı: {h}"
        i.pop("no")
        i["uyelik"] = "NATO ilanları üye ülke vatandaşlarına açık, Türkiye üye"
        yield i
