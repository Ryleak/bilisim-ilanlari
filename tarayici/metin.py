"""Türkçe metin yardımcıları. sade() uzunluğu korur: bulunan yer özgün metinden alıntılanabilir."""
import html
import re
from datetime import date, datetime

_H = str.maketrans("ÇĞIİÖŞÜçğıöşüÂâÎîÛû", "cgiiosucgiosuaaiiuu")
AYLAR = {a: i for i, a in enumerate(
    "ocak subat mart nisan mayis haziran temmuz agustos eylul ekim kasim aralik".split(), 1)}


def sade(s):
    return "".join(c if len(c) == 1 else c[0] for c in (ch.lower() for ch in (s or "").translate(_H)))


def temiz(s):
    s = re.sub(r"(?s)<(script|style|svg|noscript).*?</\1>", " ", s or "")
    s = re.sub(r"(?i)<br\s*/?>|</(p|div|li|tr|h\d)>", "\n", s)
    s = html.unescape(re.sub(r"<[^>]+>", " ", s))
    s = re.sub(r"\[/?(?:b|i|u|s|size|color|font|justify|center|left|right|url|list|table|tr|td|th|img|\*|quote|email|ul|ol|li|sup|sub)(?:=[^\]]*)?\]", " ", s, flags=re.I)
    s = re.sub(r"[ \t\r\f\v\u00a0\u200b]+", " ", s)
    return re.sub(r"\s*\n\s*", "\n", s).strip()


def tarih_sayi(s):
    m = re.search(r"(\d{1,2})[./](\d{1,2})[./](\d{4})", s or "")
    try:
        return date(int(m[3]), int(m[2]), int(m[1])) if m else None
    except ValueError:
        return None


_TARIH = re.compile(r"(\d{1,2})\s*[./]\s*(\d{1,2})\s*[./]\s*(20\d\d)|(\d{1,2})\s+(" + "|".join(AYLAR) + r")\s+(20\d\d)")


def tarihler(sade_metin):
    for m in _TARIH.finditer(sade_metin):
        try:
            d = date(int(m[3]), int(m[2]), int(m[1])) if m[1] else date(int(m[6]), AYLAR[m[5]], int(m[4]))
        except ValueError:
            continue
        yield m.start(), m.end(), d


def metindeki_son_gun(metin, bas=None):
    """'... 31 Aralık 2026 ... saat 17.00'a kadar' kalıbındaki başvuru bitişi."""
    t = sade(metin)
    ts = list(tarihler(t))
    bulunan = []
    for m in re.finditer(r"kadar|sona er|son basvuru tarihi", t):
        if m[0].startswith("son b"):
            aday = [x for x in ts if m.end() <= x[0] <= m.end() + 25]
            aday = aday[:1]
        else:
            aday = [x for x in ts if m.start() - 75 <= x[1] <= m.start()][-1:]
        cevre = t[max(0, m.start() - 350):m.end() + 200]
        if aday and "basvur" in cevre and not re.search(r"itiraz|mezun|dogan|tecil", t[max(0, m.start() - 110):m.end() + 60]):
            s = re.search(r"saat\D{0,4}(\d{1,2})[.:](\d{2})", t[aday[0][1]:m.end() + 5])
            bulunan.append((aday[0][2], f"{int(s[1]):02}:{s[2]}" if s else None))
    if bas:
        bulunan = [b for b in bulunan if b[0] >= bas]
    return min(bulunan, key=lambda b: (b[0], b[1] or "99")) if bulunan else None


def gun_ay(s, bugun=None):
    """Yılı yazılmayan '1 Mart - 12 Mart' aralığını yıllandırır (bitişi geçmişte 60 günden eski olamaz)."""
    bugun = bugun or date.today()
    p = re.findall(r"(\d{1,2})\s+(" + "|".join(AYLAR) + ")", sade(s))
    if len(p) < 2:
        return None, None
    (g1, a1), (g2, a2) = p[0], p[1]
    try:
        bit = date(bugun.year, AYLAR[a2], int(g2))
        if (bugun - bit).days > 60:
            bit = date(bugun.year + 1, AYLAR[a2], int(g2))
        bas = date(bit.year, AYLAR[a1], int(g1))
        if bas > bit:
            bas = date(bit.year - 1, AYLAR[a1], int(g1))
        return bas, bit
    except ValueError:
        return None, None
