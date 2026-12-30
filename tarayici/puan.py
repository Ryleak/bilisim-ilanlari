"""Başlıktan bilişim ilanını tanır."""
import re
from .metin import sade

ROL = [
    (20, "Denetim ve bilgi güvenliği", r"\bbt denet|bilgi (?:teknolojileri|sistemleri) denet|bilgi guvenligi|siber guvenlik|\bbgys\b|iso 27001|guvenlik (?:uzmani|muhendisi|analisti)|cyber|\bit audit|information security|(?:cloud|network|application|product|infrastructure|platform|it) security|security (?:engineer|analyst|architect|operations)|splunk|\bsiem\b|\bpki\b"),
    (20, "Sistem, ağ ve altyapı", r"devops|\bsre\b|sistem (?:yonetici|uzman|muhendisi \(|guvenilir)|\bag (?:ve|uzman|yonetici|muhendis)|network|altyapi|bilgi islem|bilisim personel|bilgi teknolojileri|\bbt\b|veri merkezi|bulut|system administrator|systems? engineer|\bict\b|\bit\b|infrastructure|\bcloud\b|platform engineer|site reliability|service operations|database admin"),
    (20, "Kurumsal yazılım", r"\berp\b|\bjava\b|arka uc|back-?end|full-?stack|is analist|kurumsal (?:yazilim|uygulama)|\bsap\b|yazilim mimar|business management systems|business analyst|backend"),
    (18, "Genel yazılım", r"yazilim|bilgisayar muh|uygulama gelistir|veri (?:muhendis|analist|taban)|yapay zeka|software|\bdeveloper\b|data engineer|machine learning|\bai\b|artificial intelligence"),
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
