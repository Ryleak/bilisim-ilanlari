"""Başlıktan bilişim ilanını tanır, metninden istenen beceri, sertifika ve deneyimi çıkarır."""
import re
from .metin import sade

ROL = [
    (20, "Denetim ve bilgi güvenliği", r"\bbt denet|bilgi (?:teknolojileri|sistemleri) denet|bilgi guvenligi|siber guvenlik|\bbgys\b|iso 27001|guvenlik (?:uzmani|muhendisi|analisti)|cyber|\bit audit|information security|(?:cloud|network|application|product|infrastructure|platform|it) security|security (?:engineer|analyst|architect|operations)|splunk|\bsiem\b|\bpki\b"),
    (20, "Sistem, ağ ve altyapı", r"devops|\bsre\b|sistem (?:yonetici|uzman|muhendisi \(|guvenilir)|\bag (?:ve|uzman|yonetici|muhendis)|network|altyapi|bilgi islem|bilisim (?:personel|sistem|uzman|muhendis)|bilgi teknolojileri|\bbt\b|veri merkezi|bulut|system administrator|systems? engineer|\bict\b|\bit\b|infrastructure|\bcloud\b|platform engineer|site reliability|service operations|database admin"),
    (20, "Kurumsal yazılım", r"\berp\b|\bjava\b|arka uc|back-?end|full-?stack|is analist|kurumsal (?:yazilim|uygulama)|\bsap\b|yazilim mimar|business management systems|business analyst|backend"),
    (18, "Genel yazılım", r"yazilim|\.net\b|dogal dil|\bnlp\b|\bllm\b|genel basvuru - muhendis|bilgisayar muh|uygulama gelistir|veri (?:muhendis|analist|taban)|yapay zeka|software|\bdeveloper\b|data engineer|machine learning|\bai\b|artificial intelligence"),
    (14, "Türkçe yapay zeka eğitimi", r"turkish.{0,40}(?:annotat|language special|evaluat)"),
]
BOLUM = r"bilgisayar (?:ve yazilim |bilimleri ve )?muh|yazilim muhendisligi|bilgisayar(?:[,/] ?[a-z\-]+(?: [a-z\-]+)?){0,8}(?: ve| veya| ya da|,)? ?[a-z\- ]{0,30}muhendisli"
UZMAN = r"uzman yard|mufettis yard|denetci yard|kontrolor|uzman personel|personel alim|uzman alim|sinavi ilani|personel alac|\buzmani?\b"
DUSUK = r"teknisyen|tekniker|\bisci\b|itfaiye|restorator|hemsire|sofor|torna|kaynakci|stajyer hava|arff|operator|garson|temizlik|engelli ve eski|\bintern(?:ship)?\b|student|\btechnician\b(?! \(cyber)"
DISI = r"gomulu|robotik|mekanik|goruntu isleme|elektro|\brf\b|aviyonik|kontrol algoritma|\bfpga\b|account executive|\bsales\b|marketing|recruit|\bhr\b|electrical|mechanical|physic"


def rol_bul(baslik):
    bt = sade(baslik)
    if re.search(DUSUK, bt):
        return 0, None
    p, a = next(((p, a) for p, a, r in ROL if re.search(r, bt)), (0, None))
    return (min(p, 6) if re.search(DISI, bt) else p), a


BECERI = {
    "Java": r"\bjava\b(?! ?script)", "Spring": r"\bspring\b", "ERP": r"\berp\b|kurumsal kaynak planlama", "Oracle": r"\boracle\b|pl/sql", "SQL": r"\bsql\b|\bmssql\b|t-sql",
    "React": r"\breact", "Docker": r"\bdocker\b|konteyner", "Kubernetes": r"kubernetes|\bk8s\b", "CI/CD": r"\bci ?/ ?cd\b", "REST / SOAP": r"\brest(?:ful)?\b(?! of)|\bsoap\b|web servis",
    "Active Directory": r"active directory|\bldap\b", "Sanallaştırma": r"hyper-v|sanallastirma|vmware|virtuali[sz]ation", "Windows Server": r"windows server|windows sunucu", "Linux": r"\blinux\b|red hat|ubuntu",
    "Güvenlik duvarı": r"firewall|guvenlik duvari", "WAF": r"\bwaf\b", "NAC": r"\bnac\b", "SIEM": r"\bsiem\b|splunk|qradar", "DLP": r"\bdlp\b", "PAM": r"\bpam\b", "Yedekleme": r"veeam|yedekleme|\bbackup\b",
    "Ağ yönetimi": r"\bvlan\b|\bmpls\b|tcp/ip|\bnetwork(?:ing)?\b|\bag (?:yonetimi|guvenligi|sistemleri)|\brouter\b", "ISO 27001": r"iso(?:/iec)? ?:?27001|\bbgys\b", "KVKK / GDPR": r"\bkvkk\b|\bgdpr\b|kisisel veri(?:lerin)? koru",
    "BT denetimi": r"\bbt denet|bilgi sistemleri denet|\bic denetim|\bit audit", "Sızma testi": r"sizma testi|\bpen(?:etration)?[ -]?test", "Zafiyet yönetimi": r"zafiyet|vulnerabilit|rapid7|nessus", "Felaket kurtarma": r"felaket kurtarma|is surekliligi|disaster recovery",
    "LLM / yapay zeka": r"\bllms?\b|buyuk dil model|\brag\b|generative ai|uretken yapay", "Python": r"\bpython\b", "PowerShell / Bash": r"powershell|\bbash\b", "C++": r"c\+\+", "C# / .NET": r"\.net\b|\bc#", "Go": r"\bgolang\b|\bgo\b(?= ?[,/)])",
    "Kafka / RabbitMQ": r"\bkafka\b|rabbitmq", "Redis": r"\bredis\b", "Elasticsearch": r"elastic ?search|opensearch|\belk\b", "PostgreSQL": r"postgre", "NoSQL": r"mongodb|nosql|cassandra", "Terraform / Ansible": r"terraform|ansible",
    "Prometheus / Grafana": r"prometheus|grafana", "Bulut (AWS / Azure)": r"\baws\b|\bazure\b|google cloud|\bgcp\b", "COBIT": r"\bcobit\b", "ITIL": r"\bitil\b", "NIST / MITRE": r"\bnist\b|mitre", "SAP": r"\bsap\b|\babap\b",
    "Makine öğrenmesi": r"makine ogrenmesi|machine learning|derin ogrenme|deep learning|pytorch|tensorflow", "Angular / Vue": r"\bangular|\bvue(?:\.?js)?\b",
}
SERTIFIKA = {
    "CISSP": r"\bcissp\b", "CISM": r"\bcism\b", "CISA": r"\bcisa\b(?! kev)", "CRISC": r"\bcrisc\b", "OSCP": r"\boscp\b", "CEH": r"\bceh\b", "Security+": r"security ?\+", "CCNA / CCNP": r"\bccn[ap]\b",
    "PRINCE2": r"prince ?2", "ITIL": r"itil[^.]{0,40}(?:certif|sertifika|foundation)", "AWS / Azure sertifikası": r"(?:aws|azure)[^.]{0,30}certif",
}


def istekler(i):
    """İlanın metninde açıkça geçen beceri, sertifika, deneyim yılı ve güvenlik belgesi."""
    m = i.get("metin") or ""
    if i.get("kurum") == "BAYKAR":  # her ilanda aynı olan tanıtım yazısı sayılmasın
        b, s = max(m.find("POZİSYONUN AMACI"), m.find("SENİ NELER BEKLİYOR"), 0), m.find("Türkiye’nin en parlak")
        m = m[b:s if s > b else None]
    t = sade(m)
    if len(t) < 120:
        return {}
    t += " " + sade(i["baslik"])
    yil = [int(x) for x in re.findall(r"(?:en az|asgari|minimum)\s*(\d{1,2})\s*(?:\([a-z]+\)\s*)?yil[^.;]{0,90}?(?:tecrube|deneyim)", t) + re.findall(r"(?<![\d.])(\d{1,2})\)?\s*\+?\s*(?:or more )?years?\b[^.;]{0,60}?experience", t) if 0 < int(x) <= 15]
    r = dict(beceri=[k for k, x in BECERI.items() if re.search(x, t)], sertifika=[k for k, x in SERTIFIKA.items() if re.search(x, t)], yil=min(yil) if yil else None,
             belge=bool(re.search(r"security clearance|nato secret|guvenlik sorusturmasi|kisi guvenlik belgesi", t)))
    return {k: v for k, v in r.items() if v}
