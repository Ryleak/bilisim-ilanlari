import re
from ..ag import getir
from ..metin import temiz, gun_ay, sade
AD, TUR, URL = "SBB Kamu İlan", "kamu", "https://kamuilan.sbb.gov.tr/"


def tara(onbellek):
    t, gor = getir(URL), set()
    ham = re.findall(r"(?s)<a href='(ilanDetay\.aspx\?kod=[^']+)'[^>]*>.*?<p class='alt_p1'>(.*?)</p>\s*<p class='alt_p2'>(.*?)<em[^>]*>\s*\((.*?)\)", t)
    ham += re.findall(r"(?s)<a href='(ilanDetay\.aspx\?kod=[^']+)'[^>]*>(?:(?!</a>).)*?<span class ='black'>(.*?)</span>.*?<span class='patrol'>(.*?)</span>.*?<span class='h5date' >(.*?)</span>", t)
    if not ham:
        raise ValueError("Sayfa düzeni değişmiş, ilan bulunamadı")
    for u, k, b, d in ham:
        k, b = temiz(k), temiz(b)
        bas, bit = gun_ay(d)
        if re.search(r"ogretim|arastirma gorev", sade(b)):
            continue
        an = "sbb:" + re.sub(r"\W+", "-", sade(f"{k} {b} {bit}"))
        if an not in gor:
            gor.add(an)
            yield dict(anahtar=an, kurum=k, baslik=b, bas=bas and bas.isoformat(), bit=bit and bit.isoformat(), url=URL, ayrinti=URL + u)
