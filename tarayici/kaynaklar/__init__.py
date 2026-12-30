"""Her modül: AD, TUR, URL ve tara(onbellek) -> [ilan sözlüğü].
Zorunlu alanlar: anahtar, kurum, baslik, url. İsteğe bağlı: konum, bas, bit, saat, metin, etiketler, tur."""
from . import kariyerkapisi, sbb, baykar, roketsan, tusas, turksat, tubitak, ilangov, duyurular, nato, cern, eumetsat, arbeitnow, uzaktan, freelancer, bankalar

MODULLER = [kariyerkapisi, sbb, baykar, roketsan, tusas, turksat, tubitak, ilangov, *duyurular.MODULLER, nato, cern, eumetsat, arbeitnow, uzaktan, freelancer, *bankalar.MODULLER]

ELLE = [
    ("ASELSAN", "savunma", "https://www.aselsan.com/tr/kariyer", "Kariyer sayfasında okunabilir ilan listesi yok, yalnız başvuru formu düğmesi var"),
    ("HAVELSAN", "savunma", "https://kariyer.havelsan.com.tr/", "Liste yalnız tarayıcıda açılıyor. 30.12.2026'da elle bakıldı: 3 genel ilan"),
    ("STM", "savunma", "https://www.stm.com.tr/tr/egitim-ve-gelisim-imkanlari", "Sitede ilan listesi yok; ilanlarını Kariyer.net ve LinkedIn'de yayımlıyor"),
    ("KUZKA", "ajans", "https://kuzka.gov.tr/", "Bot koruması var. İlanları Kariyer Kapısı'ndan geliyor"),
    ("İpekyolu Kalkınma Ajansı", "ajans", "https://ika.org.tr/", "Bot koruması var. İlanları Kariyer Kapısı'ndan geliyor"),
    ("İŞKUR", "kamu", "https://esube.iskur.gov.tr/Istihdam/AcikIsIlanAra.aspx", "Arama formu oturum istiyor; modülü henüz yazılmadı"),
    ("İBB / İSBAK", "kamu", "https://kariyer.ibb.istanbul/", "Liste yalnız tarayıcıda açılıyor; modülü henüz yazılmadı"),
    ("Dünya Bankası", "uluslararasi", "https://worldbankgroup.csod.com/ux/ats/careersite/1/home?c=worldbankgroup", "Liste oturum anahtarı istiyor. 30.12.2026'da elle bakıldı: 85 ilanın 8'i bilgi teknolojileri, bakılan ikisi yerel alım (Sofya, Chennai)"),
    ("İDKK", "kamu", "https://www.hmb.gov.tr/", "idkk.gov.tr ve icdenetim.gov.tr adresleri çözülmedi; doğru adres bulunmalı"),
    ("TPAO", "kit", "https://www.tpao.gov.tr/", "Sitenin güvenlik sertifikası doğrulanamadı; doğrulama kapatılmadı"),
    ("TCMB", "kamu", "https://insankaynaklari.tcmb.gov.tr/", "Duyuru bağlantıları düz sayfada görünmüyor"),
    ("OECD", "uluslararasi", "https://www.oecd.org/en/about/careers.html", "Site otomatik okumayı reddediyor (403)"),
    ("EBRD", "uluslararasi", "https://jobs.ebrd.com/", "İlan akışı robots.txt ile kapalı"),
    ("BM kurumları (UNDP, UNICEF, UNICC)", "uluslararasi", "https://www.unicc.org/join-us/careers/", "UNDP ve UNICEF listeleri robots.txt ile kapalı, UNICC sayfasında okunabilir liste yok"),
    ("ECMWF", "uluslararasi", "https://jobs.ecmwf.int/Home/Job", "Türkiye üye. Modülü henüz yazılmadı; liste düz sayfada boş geliyor"),
    ("İş Bankası / Softtech", "banka", "https://career2.successfactors.eu/career?company=softtechya", "Softtech'in ilan sitesi robots.txt ile otomatik okumaya tamamen kapalı. İş Bankası sitesinde bot koruması var"),
    ("VakıfBank", "banka", "https://www.vakifbank.com.tr/tr/bankamiz/hakkimizda/insan-kaynaklari/kariyer/bankacilik-ilanlari", "robots.txt insan kaynakları sayfalarını otomatik okumaya kapatmış"),
    ("VakıfBank BT kadroları", "banka", "https://www.vakifbank.com.tr/tr/bankamiz/hakkimizda/insan-kaynaklari/kariyer/bilgi-teknolojileri-pozisyonlari", "robots.txt ile kapalı. Tarihli ilan yok; üyelikle özgeçmiş bırakılıyor"),
    ("Halkbank", "banka", "https://basvuru.halkbank.com.tr/", "İlanlar TC kimlik no, parola ve doğrulama koduyla girişin arkasında"),
    ("Kalkınma Yatırım Bankası", "banka", "https://kalkinma.com.tr/hakkimizda/insan-kaynaklari/is-ilanlari-ve-basvurular", "Kendi sitesinde ilan yok; Kariyer.net ve LinkedIn'de yayımlıyor. Kariyer.net otomatik okumayı reddediyor (403)"),
    ("Garanti BBVA Teknoloji", "banka", "https://www.garantibbvateknoloji.com.tr/bizde-kariyer", "Kendi sitesinde ilan yok; başvuru düğmesi LinkedIn'e gidiyor"),
    ("Turkcell", "diger", "https://kariyerim.turkcell.com.tr/kariyer-firsatlari", "Liste yalnız tarayıcıda doluyor; modülü yok"),
    ("Turkish Technology (THY)", "diger", "https://jobs.turkishtechnology.com/", "30.12.2026'da elle bakıldı: 0 açık ilan"),
    ("Türk Telekom", "diger", "https://kariyer.turktelekom.com.tr/", "Site otomatik okumayı reddediyor (403)"),
    ("VDK", "kamu", "https://vdk.hmb.gov.tr/", "Sayfa yalnız tarayıcıda açılıyor. İlanı Kariyer Kapısı'ndan geliyor"),
]
