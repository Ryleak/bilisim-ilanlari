from ..ag import getir_json
AD, TUR, URL = "BAYKAR", "savunma", "https://kariyer.baykartech.com/tr/open-positions/"
KOK = "https://kariyer.baykartech.com"


def tara(onbellek):
    s, toplam = 1, 1
    while (s - 1) * 12 < toplam and s < 30:
        j = getir_json(f"{KOK}/tr/basvuru/serializerProgram/?page={s}&search=&program_category_ids=&type=1")
        toplam = j["count"]
        for x in j["results"]:
            if x.get("active") and x.get("visible") and not x.get("stop_application"):
                yield dict(anahtar=f"baykar:{x['id']}", kurum="BAYKAR", baslik=x["text"].strip(), etiketler=x.get("keywords_list") or [],
                           birim=(x.get("category") or {}).get("text"), url=f"{KOK}/tr/acik-pozisyonlar/detay/{x['new_slug']}")
        s += 1
