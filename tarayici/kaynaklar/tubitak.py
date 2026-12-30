from ..ag import getir_json
AD, TUR, URL = "TÜBİTAK", "savunma", "https://kariyer.tubitak.gov.tr/"


def _topla(x):
    if isinstance(x, bool):
        return 0
    if isinstance(x, int):
        return x
    if isinstance(x, dict):
        return sum(_topla(v) for k, v in x.items() if "id" != k.lower() and "kod" not in k.lower())
    return sum(map(_topla, x)) if isinstance(x, list) else 0


def tara(onbellek):
    n = _topla(getir_json("https://kariyer-backend.tubitak.gov.tr/anaSayfa/ilanKategoriSayilari", basliklar={"Origin": URL[:-1], "Referer": URL}))
    if n:
        yield dict(anahtar="tubitak:sayac", kurum="TÜBİTAK", baslik="Aktif ilan açıldı, sayfadan bak", url=URL, tur="Duyuru")
