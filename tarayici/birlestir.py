import re
from .metin import sade


def _kurum(s):
    s = re.sub(r"\(.*?\)|baskanligi|rektorlugu|genel mudurlugu|turkiye cumhuriyeti|\bt\.? ?c\.?|personel alim.*", " ", sade(s))
    return re.sub(r"[^a-z0-9]+", "", s)


def _sozler(s):
    return {w[:6] for w in re.findall(r"[a-z]{4,}|\d+", sade(s))} - {"alacak", "alimi", "ilani", "person", "sozles", "giris", "sinavi"}


def birlestir(ilanlar):
    """SBB ve ilan.gov.tr'deki tekrarları asıl kaynağa bağlar: aynı kurum + aynı bitiş günü, birden çok aday varsa başlık benzerliği."""
    asil = [i for i in ilanlar if i["kaynak"] not in ("SBB Kamu İlan", "ilan.gov.tr")]
    kalan = [i for i in ilanlar if i not in asil]
    for i in asil:
        i["kaynaklar"] = [dict(ad=i["kaynak"], url=i["url"])]
    for i in kalan:
        k = _kurum(i["kurum"])
        aday = [a for a in asil if a["kaynak"] != i["kaynak"] and i.get("bit") and i["bit"] in (a.get("kart_bit"), a.get("bit")) and _kurum(a["kurum"]) and (k in _kurum(a["kurum"]) or _kurum(a["kurum"]) in k)]
        kardes = [x for x in kalan if _kurum(x["kurum"]) == k and x.get("bit") == i["bit"]]
        en = max(aday, key=lambda a: len(_sozler(a["baslik"]) & _sozler(i["baslik"])), default=None)
        if en and (len(_sozler(en["baslik"]) & _sozler(i["baslik"])) or (len(aday) == 1 and len(kardes) == 1)):
            en["kaynaklar"].append(dict(ad=i["kaynak"], url=i["url"]))
            if not en.get("metin") and i.get("metin"):
                en["metin"] = i["metin"]
        else:
            i["kaynaklar"] = [dict(ad=i["kaynak"], url=i["url"])]
            asil.append(i)
    return asil
