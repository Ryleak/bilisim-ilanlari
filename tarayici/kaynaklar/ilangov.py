from ..ag import getir_json
from ..metin import sade
AD, TUR, URL = "ilan.gov.tr", "kamu", "https://www.ilan.gov.tr/ilan/kategori/693/personel-alimi"


def tara(onbellek):
    j = getir_json("https://www.ilan.gov.tr/api/api/services/app/Ad/AdsByFilter", {"keys": {"txv": [693]}, "skipCount": 0, "maxResultCount": 60}, {"Referer": URL})
    for x in j["result"]["ads"]:
        if "ogretim" in sade(x["title"]) or "arastirma gorev" in sade(x["title"]):
            continue
        yield dict(anahtar=f"ilangov:{x['id']}", kurum=x.get("advertiserName") or "-", baslik=x["title"], konum=x.get("addressCityName"),
                   bas=(x.get("publishStartDate") or "")[:10], url="https://www.ilan.gov.tr" + (x.get("urlStr") or ""))
