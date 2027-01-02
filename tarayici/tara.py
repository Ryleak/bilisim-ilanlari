"""python -m tarayici.tara: kaynakları okur, site/ilanlar.json dosyasını yazar."""
import json
import re
import sys
import time
from datetime import date, datetime
from pathlib import Path
from .ag import getir, Engel
from .birlestir import birlestir
from .kaynaklar import MODULLER, ELLE, elle
from .metin import temiz, sade
from .puan import rol_bul, istekler, BOLUM, UZMAN, DUSUK

KOK = Path(__file__).resolve().parent.parent
ONBELLEK, CIKTI = KOK / "onbellek.json", KOK / "site" / "ilanlar.json"
HABER = KOK / "haber.md"
YEREL = KOK / "yerel.json"  # yurt dışından açılmayan kamu sitelerinin Türkiye'den okunmuş listesi
AYRINTI_SINIRI = 45


def ilgili(i):
    if i.get("ilgili") is not None:
        return bool(i["ilgili"])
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
    cikti = []
    for i in birlestir(hepsi):
        if i["bit"] and i["bit"] < bugun:
            continue
        x = {k: i[k] for k in ("kurum", "baslik", "konum", "bas", "bit", "saat", "maas", "url", "alan", "kaynak")}
        x.update(id=i["anahtar"], ilk=i.get("ilk") or i["bas"], etiketler=(i.get("etiketler") or [])[:4], uygun=ilgili(i))
        if x["uygun"]:
            x.update(rol=rol_bul(i["baslik"])[1], **(i.get("istek") or istekler(i)))
        cikti.append({k: v for k, v in x.items() if v not in (None, [], False)})
    cikti.sort(key=lambda i: (i.get("bit") or "9999", i["kurum"]))
    CIKTI.write_text(json.dumps(dict(zaman=datetime.now().astimezone().isoformat(timespec="minutes"), ilanlar=cikti, kaynaklar=kaynaklar), ensure_ascii=False), encoding="utf-8")
    return cikti


def haberle(depo, ilanlar):
    """Yeni ilanlar ve son 3 günü kalanlar. Aynı haber iki kez verilmez; ilk çalışmada yalnız son günü yaklaşanlar yazılır."""
    gorulen, ilk = set(depo.get("_gorulen", [])), "_gorulen" not in depo
    kisa = lambda s: re.sub(r"[\[\]<>`*_|]", " ", str(s)).replace("@", "(a)")[:110]
    satir = lambda i: f"- [{kisa(i['baslik'])}]({i['url']}) · {kisa(i['kurum'])}" + (f" · son gün {i['bit'][8:]}.{i['bit'][5:7]}.{i['bit'][:4]}" + (f" {i['saat']}" if i["saat"] else "") if i["bit"] else "") + (f" · {kisa(i['maas'])}" if i["maas"] else "")
    kalan = lambda i: (date.fromisoformat(i["bit"]) - date.today()).days if i["bit"] else 99
    son = [i for i in ilanlar if kalan(i) <= 3 and "son:" + i["url"] not in gorulen and i["alan"] != "proje"]
    yeni = [] if ilk else [i for i in ilanlar if i["url"] + i["baslik"] not in gorulen]
    b = []
    if yeni:
        b += [f"### {len(yeni)} yeni ilan", *map(satir, yeni[:30])] + ([f"- ve {len(yeni) - 30} ilan daha"] if len(yeni) > 30 else [])
    if son:
        b += [f"### {len(son)} ilanda son 3 gün", *map(satir, son[:30])]
    HABER.unlink(missing_ok=True)
    if b:
        HABER.write_text("\n".join(["@Ryleak", *b, "", "[Bütün ilanlar](https://ryleak.github.io/bilisim-ilanlari/)"]), encoding="utf-8")
    depo["_gorulen"] = sorted(gorulen | {i["url"] + i["baslik"] for i in ilanlar} | {"son:" + i["url"] for i in son})[-6000:]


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
            for a, i in ilanlar.items():
                e = onceki["ilanlar"].get(a)
                # Kaynak ilk kez okunuyorsa hiçbiri "yeni" sayılmaz
                i["ilk"] = (e.get("ilk") or i.get("bas")) if e else (date.today().isoformat() if onceki["ilanlar"] else i.get("bas"))
            depo[m.AD] = {"alan": m.TUR, "ilanlar": ilanlar}
            durum, mesaj = "calisiyor", ""
        except Exception as h:  # bir kaynak düşerse ötekiler sürsün
            durum, mesaj = "elle" if isinstance(h, Engel) else "bozuk", f"{h}"[:200]
            if m.AD in yerel["kaynaklar"]:
                depo[m.AD] = yerel["kaynaklar"][m.AD]
                durum, mesaj = "yerel", f"GitHub sunucusundan açılmıyor. Liste {yerel['zaman']} tarihinde Türkiye'den okundu"
            if isinstance(h, Engel) and (e := elle.oku(m.AD)):
                depo[m.AD] = {"alan": m.TUR, "ilanlar": {i["anahtar"]: i for i in e[1]}}
                durum, mesaj = "bakildi", e[0]
        kaynaklar.append(dict(ad=m.AD, url=m.URL, durum=durum, mesaj=mesaj, adet=len(depo.get(m.AD, onceki)["ilanlar"])))
        print(f"{durum:10} {m.AD:26} {kaynaklar[-1]['adet']:>4} {time.monotonic() - t0:5.0f} sn  {mesaj}", flush=True)
    for a, alan, u, n in ELLE:
        e = elle.oku(a)
        depo.pop(a, None)
        if e:
            depo[a] = {"alan": alan, "ilanlar": {i["anahtar"]: i for i in e[1]}}
        kaynaklar.append(dict(ad=a, url=u, durum="bakildi" if e else "elle", mesaj=e[0] if e else n, adet=len(e[1]) if e else None))
    ilanlar = yaz({k: v for k, v in depo.items() if k != "_gorulen"}, kaynaklar)
    haberle(depo, [{"bit": None, "saat": None, "maas": None, **i} for i in ilanlar if i.get("uygun")])
    ONBELLEK.write_text(json.dumps(depo, ensure_ascii=False, default=str), encoding="utf-8")
    print(len(ilanlar), "ilan yazıldı,", sum(1 for i in ilanlar if i.get("uygun")), "bilişim")
    if not any(k["durum"] == "calisiyor" for k in kaynaklar):
        sys.exit("Hiçbir kaynak okunamadı")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    calistir()
