from datetime import date
from ..ag import getir_json
from ..metin import temiz, sade
AD, TUR, URL = "Kariyer Kapısı", "kamu", "https://kariyerkapisi.gov.tr/isealim"
API = "https://api.kariyerkapisi.gov.tr/api"
B = {"Origin": "https://kariyerkapisi.gov.tr", "Referer": "https://kariyerkapisi.gov.tr/"}


def tara(onbellek):
    j = getir_json(API + "/ilan/GetIseAlimPage", {"krM_ID": 0, "searchText": "", "il": "0", "ilanTuru": "0"}, B)
    for x in j["searchIlan"]:
        bit = x.get("bitTarih") or ""
        if bit and bit[:10] < date.today().isoformat():
            continue
        kurum = x["kurumAdi"].strip()
        baslik = x["ilanBaslik"].strip()
        if baslik.upper().startswith(kurum.upper()):
            baslik = baslik[len(kurum):].strip(" -–") or baslik
        ilan = dict(anahtar="kk:" + x["guid"], kurum=kurum, baslik=baslik, bas=(x.get("basTarih") or "")[:10], bit=bit[:10],
                    saat=bit[11:16] if bit[11:16] not in ("", "23:59", "00:00") else None, tur=x.get("ilanTuru"),
                    url="https://kariyerkapisi.gov.tr/IlanDetay?i=" + x["guid"])
        eski = onbellek.get(ilan["anahtar"])
        if eski and eski.get("metin") and eski.get("ham_bit") == bit:
            ilan.update(metin=eski["metin"], konum=eski.get("konum"))
        else:
            g = {"ilanGuid": x["guid"]}
            try:
                metin = temiz(getir_json(API + "/ilan/GetIlanPreviewPublic", g, B).get("ilanMetni"))
                alt = getir_json(API + "/altilan/GetAltIlanInfoByIlanIdPublic", g, B) or []
                uyan = [a for a in alt if "bilgisayar" in sade(a["ilanBaslik"] + (a.get("ilanMetni") or ""))]
                iller = [k["il"] for a in (uyan or alt) for k in a.get("kontenjanList") or [] if k.get("il")]
                for a in (uyan or alt)[:6]:
                    kon = ", ".join(f"{k['il']}: {k['kontenjan']}" for k in a.get("kontenjanList") or [])
                    metin += f"\n\n## Kadro: {a['ilanBaslik']} ({kon})\n" + temiz(a.get("ilanMetni"))
                ilan.update(metin=metin, konum=", ".join(dict.fromkeys(iller))[:120] or None)
            except (OSError, ValueError, KeyError, TypeError) as e:
                ilan["uyari"] = f"Ayrıntı okunamadı: {e}"
        ilan["ham_bit"] = bit
        yield ilan
