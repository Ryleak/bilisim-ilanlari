"""Nazik HTTP: robots.txt'e uyar, aynı siteye istekler arasında bekler, bot korumasını aşmaz."""
import json
import re
import time
import urllib.error
import urllib.request
import urllib.robotparser
from urllib.parse import unquote, urlsplit

UA = "Mozilla/5.0 (compatible; kisisel-ilan-okuyucu/0.1)"
ARALIK = 1.6
_son, _robots = {}, {}


class Engel(Exception):
    """Site otomatik okumaya izin vermiyor; elle bakılmalı."""


def _ham(istek, sure=35):
    with urllib.request.urlopen(istek, timeout=sure) as r:
        b = r.read(12_000_000)
        if b[:5] == b"%PDF-":
            return _pdf(b)
        return b.decode(r.headers.get_content_charset() or "utf-8", "replace")


def _pdf(b):
    from io import BytesIO
    from pypdf import PdfReader
    try:
        return "\n".join((s.extract_text() or "") for s in PdfReader(BytesIO(b)).pages[:25])
    except Exception as h:
        raise ValueError(f"PDF okunamadı: {h}") from h


def kural_izni(metin, yol):
    """RFC 9309: '*' grubunda en uzun eşleşen kural geçerli. Python'un robotparser'ı ilk eşleşende durduğu için kullanılmıyor."""
    ajanlar, kural_basladi, eslesen = [], False, []
    for satir in metin.lstrip("\ufeff").splitlines():
        ad, ayrac, deger = satir.split("#")[0].partition(":")
        ad, deger = ad.strip().lower(), deger.strip()
        if not ayrac:
            continue
        if ad == "user-agent":
            if kural_basladi:
                ajanlar, kural_basladi = [], False
            ajanlar.append(deger)
        elif ad in ("allow", "disallow"):
            kural_basladi = True
            kalip = re.escape(unquote(deger)).replace(r"\*", ".*")
            kalip = kalip[:-2] + "$" if kalip.endswith(r"\$") else kalip
            if deger and "*" in ajanlar and re.match(kalip, unquote(yol)):
                eslesen.append((len(deger), ad == "allow"))
    return max(eslesen)[1] if eslesen else True


def _izin(url):
    p = urlsplit(url)
    kok = f"{p.scheme}://{p.netloc}"
    if kok not in _robots:
        rp, kural = urllib.robotparser.RobotFileParser(), ""
        try:
            t = _ham(urllib.request.Request(kok + "/robots.txt", headers={"User-Agent": UA}), 15)
            kural = "" if "<html" in t[:600].lower() else t
            rp.parse(kural.splitlines())
        except urllib.error.HTTPError as e:
            if e.code in (401, 403):
                kural = "User-agent: *\nDisallow: /"
            else:
                rp.parse([])
        except OSError:
            rp.parse([])
        _robots[kok] = (rp, kural)
        rp.modified()
    rp, kural = _robots[kok]
    return kural_izni(kural, (p.path or "/") + (f"?{p.query}" if p.query else "")), rp.crawl_delay("*") or 0


def getir(url, veri=None, basliklar=None):
    izin, gecikme = _izin(url)
    if not izin:
        raise Engel("robots.txt bu adresi otomatik okumaya kapatmış")
    ev = urlsplit(url).netloc
    bekle = _son.get(ev, 0) + max(ARALIK, gecikme) - time.monotonic()
    if bekle > 0:
        time.sleep(bekle)
    h = {"User-Agent": UA, "Accept-Language": "tr,en;q=0.5", **(basliklar or {})}
    govde = None
    if veri is not None:
        govde = json.dumps(veri).encode()
        h.setdefault("Content-Type", "application/json")
    try:
        try:
            t = _ham(urllib.request.Request(url, govde, h))
        except (TimeoutError, ConnectionError):  # geçici kesinti: bekle, bir kez daha dene
            time.sleep(10)
            t = _ham(urllib.request.Request(url, govde, h), 60)
    except urllib.error.HTTPError as e:
        if e.code in (401, 403, 429):
            raise Engel(f"site {e.code} döndürdü") from e
        raise
    finally:
        _son[ev] = time.monotonic()
    if re.search(r"<title>\s*(Bir dakika lütfen|Just a moment|Attention Required)", t[:4000]):
        raise Engel("bot koruması sayfası geldi")
    return t


def getir_json(url, veri=None, basliklar=None):
    return json.loads(getir(url, veri, basliklar))
