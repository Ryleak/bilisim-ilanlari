import re
from datetime import date, datetime, timedelta, timezone
from types import SimpleNamespace
from ..ag import getir, getir_json
from ..metin import temiz, sade, tarihler, tarih_sayi
from ..puan import rol_bul
from .roketsan import hrpeak

TR = timezone(timedelta(hours=3))


def _hr(ad, on, url):
    return SimpleNamespace(AD=ad, TUR="banka", URL=url, tara=lambda onbellek: hrpeak(ad, on, url))


def gun(d):
    """Milisaniye, ISO metni, gg.aa.yyyy ya da [yıl, ay, gün] -> ISO gün."""
    if not d:
        return None
    if isinstance(d, (int, float)):
        return datetime.fromtimestamp(d / 1000, TR).date().isoformat()
    if isinstance(d, list):
        return date(*d[:3]).isoformat()
    if re.match(r"\d{4}-\d\d-\d\d", d):
        if d.endswith("Z"):  # UTC gece yarısı Türkiye'de ertesi güne düşebilir
            return datetime.fromisoformat(d).astimezone(TR).date().isoformat()
        return d[:10]
    y = tarih_sayi(d)
    return y and y.isoformat()


AKBANK = "https://kariyer.akbank.com/shared/advert-list"
AKBANK_API = "https://api.akbank.com/api/v1/crm/candidateportal/advert/"


def akbank(onbellek):
    liste = getir_json(AKBANK_API + "list", {})
    if not isinstance(liste, list):
        raise ValueError("Akbank ilan listesinin biçimi değişmiş")
    for a in liste:
        anahtar = "akbank:" + a["id"].lower()
        metin = (onbellek.get(anahtar) or {}).get("metin")
        if not metin and rol_bul(a["title"])[0] >= 12:  # yalnız ilgili ilanın ayrıntısı okunur
            d = getir_json(AKBANK_API + "detail", {"id": a["id"]})
            metin = "\n".join(temiz(d[k]) for k in ("jobDescriptionHeader", "jobDescription", "jobQualificationsHeader", "jobQualifications", "workModelDetail") if d.get(k))
        yield dict(anahtar=anahtar, kurum="Akbank", baslik=temiz(a["title"]), konum=a.get("city"), bas=gun(a.get("createDate")),
                   bit=gun(a.get("applicationDeadLine")), url=f"{AKBANK}/{a['id']}", metin=metin,
                   etiketler=[e for e in (a.get("workModel"), a.get("workType")) if e])


BORSA = "https://kariyer.borsaistanbul.com/"


def borsa(onbellek):
    liste = getir_json(BORSA + "api/recruitment/home/advert")
    if not isinstance(liste, list):
        raise ValueError("Borsa İstanbul ilan listesinin biçimi değişmiş")
    for a in liste:
        ad = a["advertName"]
        ad = ad["advertName"] if isinstance(ad, dict) else ad
        yield dict(anahtar=f"borsaistanbul:{a['id']}", kurum="Borsa İstanbul", baslik=temiz(ad), konum="İstanbul", bas=gun(a.get("advertOpeningDate")),
                   bit=gun(a.get("advertClosingDate")), url=f"{BORSA}#/announcement/{a['id']}", metin=temiz(a.get("advertText") or "") or None)


ILBANK = "https://www.ilbank.gov.tr/sayfa/sinav-ilanlari"


def ilbank(onbellek):
    """Tek sayfa: ilan yokken içerik alanı boş, ilan çıkınca metin ve bağlantı geliyor."""
    m = re.search(r'(?s)<div class="desc">(.*?)<!-- Go to www\.addthis', getir(ILBANK))
    if not m:
        raise ValueError("Sayfa düzeni değişmiş, ilan alanı bulunamadı")
    t = temiz(re.sub(r"(?s)<!--.*?-->", "", m[1])).strip()
    if not t:
        return
    gunler = [d for _, _, d in tarihler(sade(t))]
    if gunler and max(gunler) < date.today():
        return
    yield dict(anahtar=f"ilbank:{sade(t)[:80]}", kurum="İLBANK", baslik=t.splitlines()[0][:140], konum=None, url=ILBANK, metin=t[:9000])


MODULLER = [_hr("Ziraat Teknoloji", "ziraattek", "https://ziraatteknoloji.hrpeak.com/jobs"),
            _hr("Ziraat Katılım", "ziraatkatilim", "https://kariyer.ziraatkatilim.com.tr/jobs"),
            SimpleNamespace(AD="Akbank", TUR="banka", URL=AKBANK, tara=akbank),
            SimpleNamespace(AD="Borsa İstanbul", TUR="banka", URL=BORSA, tara=borsa),
            SimpleNamespace(AD="İLBANK", TUR="banka", URL=ILBANK, tara=ilbank)]
