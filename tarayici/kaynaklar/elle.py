"""Otomatik okunamayan siteler için gözle bakılıp elle yazılan ilanlar: yayin/elle.json.
21 günden eski bakışın ilanları gösterilmez; kapanmış ilan açık görünmesin."""
import json
from datetime import date
from pathlib import Path

KOK = Path(__file__).resolve().parents[2]
SURE = 21


def oku(ad, bugun=None):
    """(mesaj, ilanlar) döner; kayıt yoksa ya da eskiyse None."""
    yol = next((y for y in (KOK / "elle.json", KOK / "yayin" / "elle.json") if y.exists()), None)
    k = yol and json.loads(yol.read_text(encoding="utf-8")).get(ad)
    if not k or ((bugun or date.today()) - date.fromisoformat(k["bakildi"])).days > SURE:
        return None
    g = date.fromisoformat(k["bakildi"])
    return f"{g:%d.%m.%Y} tarihinde gözle bakıldı. {k['mesaj']}", [{**i, "kurum": i.get("kurum", ad), "ilk": i.get("bas") or k["bakildi"]} for i in k["ilanlar"]]
