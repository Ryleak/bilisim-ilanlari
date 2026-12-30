import re
from ..ag import getir
from ..metin import temiz, tarih_sayi
AD, TUR, URL = "ROKETSAN", "savunma", "https://kariyer.roketsan.com.tr/jobs"


def hrpeak(kurum, on, url):
    t = getir(url)
    satir = re.findall(r'(?s)<a href="(/[a-z0-9]+\.job)" class="PL">(.*?)</a>(?:<span class=location>(.*?)</span>)?.*?<td align="center">\s*([\d.]+)', t)
    if not satir and "bulunamad" not in t:
        raise ValueError("Sayfa düzeni değişmiş, ilan bulunamadı")
    kok = url.rsplit("/", 1)[0]
    for u, b, k, d in satir:
        y = tarih_sayi(d)
        yield dict(anahtar=f"{on}:{u[1:-4]}", kurum=kurum, baslik=temiz(b), konum=temiz(k) or None, bas=y and y.isoformat(), url=kok + u)


def tara(onbellek):
    return hrpeak("ROKETSAN", "roketsan", URL)
