"""Freelancer.com açık proje listesi. Arama gevşek eşleştiği için başlık, beceri, bütçe ve konum burada süzülür."""
import re
from datetime import datetime, timedelta, timezone
from urllib.parse import urlencode
from ..ag import getir_json
from ..metin import temiz, sade
AD, TUR, URL = "Freelancer.com (proje)", "proje", "https://www.freelancer.com/jobs/"
API = "https://www.freelancer.com/api/projects/0.1/projects/active/?"
ARAMA = ("iso 27001", "vulnerability assessment", "penetration testing", "network security", "firewall", "fortigate", "active directory", "windows server", "linux server", "hyper-v", "java spring", "security audit")
TR = timezone(timedelta(hours=3))
KONU = r"iso ?27001|vulnerab|penetration|pentest|cyber|security (?:audit|assess|review|engineer|consult|harden|polic)|secure .*(?:access|server) review|firewall|fortigate|sophos|palo alto|active directory|windows server|linux|ubuntu|hyper-v|vmware|veeam|network (?:engineer|admin|security|setup|config)|\bvpn\b|\bvlan\b|cisco|\bsiem\b|\bjava\b(?! ?script)|spring boot|server (?:setup|config|migrat|admin|harden|recover)|sql server|\bgdpr\b|compliance"
BECERI = {"Computer Security", "Internet Security", "Web Security", "Network Security", "System Admin", "Network Administration", "Cisco", "Active Directory", "Windows Server", "Linux", "Java", "J2EE", "Spring Boot", "Security", "Database Management", "Database Administration", "Microsoft SQL Server", "Penetration Testing", "Risk Management", "ISO 27001"}
DISI = r"\bonsite\b|on-site|\bfemale\b|sales|video|animation|logo|game|recover (?:facebook|instagram)|auto-?claim|lecture|assignment|homework|thesis|hack|mitm|bypass|wordpress|android|proxy|trading|unity|unreal|\bbot\b|[^\x00-\u024f\u2000-\u206f]"
EN_AZ_USD = 100


def tutar(x):
    """(gösterim, dolar karşılığı). Saatlik işte dolar karşılığı saatliktir."""
    b, p = x.get("budget") or {}, x.get("currency") or {}
    a, u = b.get("minimum"), b.get("maximum")
    if not (a or u):
        return None, 0
    y = "-".join(dict.fromkeys(f"{int(n):,}".replace(",", ".") for n in (a, u) if n))
    return ("Saatte " if x.get("type") == "hourly" else "Proje: ") + f"{y} {p.get('code', '')}", (u or a) * (p.get("exchange_rate") or 0)


def uygun(x, bugun):
    b, usd = sade(x["title"]), tutar(x)[1]
    yer = any("Local" in j["name"] for j in x.get("jobs") or [])
    if x.get("local") or yer or x.get("language") not in ("en", "tr") or re.search(DISI, b):
        return False
    if (bugun - datetime.fromtimestamp(x["submitdate"], TR)).days > 10 or usd < (15 if x.get("type") == "hourly" else EN_AZ_USD):
        return False
    return bool(re.search(KONU, b)) and bool(BECERI & {j["name"] for j in x.get("jobs") or []})


def tara(onbellek):
    simdi = datetime.now(TR)
    for q in ARAMA:
        d = getir_json(API + urlencode(dict(query=q, limit=50, full_description="true", job_details="true", sort_field="time_updated")))
        for x in d["result"]["projects"]:
            if not uygun(x, simdi):
                continue
            t = datetime.fromtimestamp(x["submitdate"], TR)
            n = (x.get("bid_stats") or {}).get("bid_count")
            yield dict(anahtar=f"freelancer:{x['id']}", kurum="Freelancer.com müşterisi", baslik=temiz(x["title"]), konum="Uzaktan", url="https://www.freelancer.com/projects/" + x["seo_url"],
                       maas=tutar(x)[0], bas=t.date().isoformat(), bit=(t + timedelta(days=x.get("bidperiod") or 7)).date().isoformat(), ilgili=True,
                       metin=temiz(x.get("description") or "")[:6000], etiketler=[f"{n} teklif var"] if n is not None else [])
