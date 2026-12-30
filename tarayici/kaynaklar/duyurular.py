"""Kurumların kendi duyuru sayfaları: personel alımıyla ilgili bağlantıları yakalar."""
import re
from datetime import date
from types import SimpleNamespace
from urllib.parse import urljoin
from ..ag import getir
from ..metin import sade, temiz, tarih_sayi

EVET = re.compile(r"personel al|uzman yard|denetci yard|mufettis yard|uzman al|sozlesmeli (?:bilisim )?personel|bilisim personel|giris sinavi|yarisma sinavi|memur alim|avukat alim")
HAYIR = re.compile(r"sonuc|gorevde yuksel|sozlu sinav|mulakat|yedek|kazanan|itiraz|yazili|atama")


def _yap(ad, tur, url, on):
    def tara(onbellek):
        t, gor = getir(url), set()
        yil = date.today().year
        for h, x in re.findall(r'(?s)<a [^>]*href="([^"]+)"[^>]*>(.*?)</a>', t):
            x = re.sub(r"\s+", " ", temiz(x))
            s = sade(x)
            yillar = [int(y) for y in re.findall(r"20[12]\d", x)]
            if len(x) < 18 or not EVET.search(s) or HAYIR.search(s) or (yillar and max(yillar) < yil) or s in gor:
                continue
            y = tarih_sayi(x)
            if y and (date.today() - y).days > 45:
                continue
            gor.add(s)
            yield dict(anahtar=f"{on}:{re.sub(r'[^a-z0-9]+', '-', s)[:90]}", kurum=ad, baslik=x[:200], url=urljoin(url, h), tur="Duyuru")
    return SimpleNamespace(AD=ad, TUR=tur, URL=url, tara=tara)


MODULLER = [
    _yap("BDDK", "kamu", "https://www.bddk.org.tr/Duyuru/Liste/41", "bddk"),
    _yap("SPK", "kamu", "https://spk.gov.tr/duyurular", "spk"),
    _yap("BTK", "kamu", "https://www.btk.gov.tr/duyurular", "btk"),
    _yap("KVKK", "kamu", "https://www.kvkk.gov.tr/", "kvkk"),
    _yap("Kalkınma Ajansları", "ajans", "https://ka.gov.tr/", "ka"),
    _yap("BOTAŞ", "kit", "https://www.botas.gov.tr/", "botas"),
]
