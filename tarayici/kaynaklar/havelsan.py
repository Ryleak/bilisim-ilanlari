from datetime import date
from ..ag import getir_json
from ..metin import temiz
AD, TUR, URL = "HAVELSAN", "savunma", "https://kariyer.havelsan.com.tr/"


def _gun(g):
    return date(*g[:3]).isoformat() if g and g[0] < 2100 else None  # 9999: son gün yok


def tara(onbellek):
    for x in getir_json("https://gwkariyer.havelsan.com.tr/hr-all/applicationService/application/getDashboardAnnouncementsJson", basliklar={"Referer": URL}):
        a = x.get("announcementDetailForApplicantModel") or {}
        if x.get("status") == "ACTIVE" and not x.get("hidden") and a.get("id"):
            yield dict(anahtar=f"havelsan:{a['id']}", kurum="HAVELSAN", baslik=x["announcementName"].strip(), tur=x.get("workingType"), url=URL,
                       bas=_gun(x.get("beginDate")), bit=_gun(x.get("endDate")), metin=temiz(a.get("detail") or "")[:20000])
