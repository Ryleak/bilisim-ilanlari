import re
from ..ag import getir
from ..metin import temiz, tarih_sayi
AD, TUR, URL = "EUMETSAT", "uluslararasi", "https://eumetsat.onlyfy.jobs/"


def tara(onbellek):
    t = getir(URL)
    r = re.findall(r'(?s)data-testid="job-card"[^>]*href="(/en/job/[a-z0-9]+)".*?data-testid="job-title">(.*?)</h3>.*?data-testid="job-more-info">(.*?)</div>', t)
    if not r and "0 jobs" not in t:
        raise ValueError("Sayfa düzeni değişmiş, ilan bulunamadı")
    for u, b, ek in r:
        p = [x.strip() for x in temiz(ek).split("|")]
        g = [tarih_sayi(x) for x in p if tarih_sayi(x)]
        yield dict(anahtar="eumetsat:" + u.rsplit("/", 1)[1], kurum="EUMETSAT", baslik=temiz(b), konum=p[0], url="https://eumetsat.onlyfy.jobs" + u,
                   bas=g[0].isoformat() if len(g) > 1 else None, bit=g[-1].isoformat() if g else None, uyelik="EUMETSAT üye ülke vatandaşı alıyor, Türkiye üye. Şartları ilandan doğrula")
