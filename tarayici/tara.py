"""python -m tarayici.tara: kaynakları okur, site/ilanlar.json dosyasını yazar."""
import json
import re
import sys
import time
from datetime import date, datetime
from pathlib import Path
from .ag import getir, Engel
from .birlestir import birlestir
from .kaynaklar import MODULLER, ELLE
from .metin import temiz, sade
from .puan import rol_bul, BOLUM, UZMAN, DUSUK

KOK = Path(__file__).resolve().parent.parent
ONBELLEK, CIKTI = KOK / "onbellek.json", KOK / "site" / "ilanlar.json"
YEREL = KOK / "yerel.json"  # yurt dışından açılmayan kamu sitelerinin Türkiye'den okunmuş listesi
AYRINTI_SINIRI = 45


def ilgili(i):
    if i.get("ilgili"):
        return True
    b = sade(i["baslik"])
    if re.search(DUSUK, b):
        return False
    return rol_bul(i["baslik"])[0] >= 14 or bool(re.search(UZMAN, b) and re.search(BOLUM, sade(i.get("metin") or "")))


def ayrintila(m, ilanlar, eski):
    n = 0
    for i in ilanlar:
        e = eski.get(i["anahtar"])
        if not i.get("metin") and e and e.get("metin"):
            i["metin"] = e["metin"]
        # Yalnız bölüm şartı metinden anlaşılacak uzman ilanlarının sayfası açılır
        if i.get("metin") or i.get("tur") == "Duyuru" or m.AD == "Kariyer Kapısı" or n >= AYRINTI_SINIRI or not re.search(UZMAN, sade(i["baslik"])):
            continue
        n += 1
        try:
            t = temiz(getir(i.get("ayrinti") or i["url"], basliklar={"Referer": m.URL}))
            if len(t) >= 200 and "Aradığınız sayfa bulunamadı" not in t[:400]:
                i["metin"] = t[:40000]
        except (OSError, Engel, ValueError):
            pass


def yaz(depo, kaynaklar):
    bugun, hepsi = date.today().isoformat(), []
    for ad, k in depo.items():
        for i in k["ilanlar"].values():
            i = {"bit": None, "bas": None, "saat": None, "konum": None, "tur": None, "maas": None, **i}
            hepsi.append({**i, "kaynak": ad, "alan": k["alan"], "kart_bit": i["bit"]})
    cikti = [{**{k: i[k] for k in ("kurum", "baslik", "konum", "bas", "bit", "saat", "maas", "url", "alan", "kaynak")}, "etiketler": (i.get("etiketler") or [])[:4]}
             for i in birlestir(hepsi) if ilgili(i) and (not i["bit"] or i["bit"] >= bugun)]
    cikti.sort(key=lambda i: (i["bit"] or "9999", i["kurum"]))
    CIKTI.write_text(json.dumps(dict(zaman=datetime.now().astimezone().isoformat(timespec="minutes"), ilanlar=cikti, kaynaklar=kaynaklar), ensure_ascii=False), encoding="utf-8")
    return len(cikti)


def calistir():
    depo = json.loads(ONBELLEK.read_text(encoding="utf-8")) if ONBELLEK.exists() else {}
    yerel = json.loads(YEREL.read_text(encoding="utf-8")) if YEREL.exists() else {"zaman": "", "kaynaklar": {}}
    kaynaklar = []
    for m in MODULLER:
        t0, onceki = time.monotonic(), depo.get(m.AD, {"alan": m.TUR, "ilanlar": {}})
        try:
            ilanlar = {i["anahtar"]: i for i in m.tara(onceki["ilanlar"])}
            if not ilanlar and len(onceki["ilanlar"]) >= 5:
                raise ValueError("Liste boş geldi, önceki ilanlar korunuyor")
            ayrintila(m, ilanlar.values(), onceki["ilanlar"])
            depo[m.AD] = {"alan": m.TUR, "ilanlar": ilanlar}
            durum, mesaj = "calisiyor", ""
        except Exception as h:  # bir kaynak düşerse ötekiler sürsün
            durum, mesaj = "elle" if isinstance(h, Engel) else "bozuk", f"{h}"[:200]
            if m.AD in yerel["kaynaklar"]:
                depo[m.AD] = yerel["kaynaklar"][m.AD]
                durum, mesaj = "yerel", f"GitHub sunucusundan açılmıyor. Liste {yerel['zaman']} tarihinde Türkiye'den okundu"
        kaynaklar.append(dict(ad=m.AD, url=m.URL, durum=durum, mesaj=mesaj, adet=len(depo.get(m.AD, onceki)["ilanlar"])))
        print(f"{durum:10} {m.AD:26} {kaynaklar[-1]['adet']:>4} {time.monotonic() - t0:5.0f} sn  {mesaj}", flush=True)
    kaynaklar += [dict(ad=a, url=u, durum="elle", mesaj=n, adet=None) for a, _, u, n in ELLE]
    ONBELLEK.write_text(json.dumps(depo, ensure_ascii=False, default=str), encoding="utf-8")
    print(yaz(depo, kaynaklar), "ilan yazıldı")
    if not any(k["durum"] == "calisiyor" for k in kaynaklar):
        sys.exit("Hiçbir kaynak okunamadı")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    calistir()
