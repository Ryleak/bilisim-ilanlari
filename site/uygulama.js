// Takip, notlar ve beceri seçimi yalnız bu tarayıcıda (localStorage) durur, hiçbir yere gönderilmez.
const ALAN = {
  savunma: ['Savunma', ['savunma']], kamu: ['Kamu', ['kamu', 'kit', 'ajans']], yurtdisi: ['Yurt dışı', ['uluslararasi', 'yurtdisi']],
  ekis: ['Ek iş', ['ekis', 'proje']], banka: ['Banka', ['banka', 'diger']],
};
const ALAN_AD = { savunma: 'Savunma', kamu: 'Kamu', kit: 'KİT', ajans: 'Kalkınma ajansı', banka: 'Banka', uluslararasi: 'Uluslararası kurum', yurtdisi: 'Yurt dışı özel sektör', ekis: 'Uzaktan ek iş', proje: 'Proje bazlı iş', diger: 'Diğer' };
const DURUM = { kaydet: 'Kaydettim', basvur: 'Başvurdum', mulakat: 'Mülakat', sonuc: 'Sonuçlandı' };
const VARSAYILAN = ['Java', 'Spring', 'ERP', 'Oracle', 'SQL', 'React', 'Docker', 'Kubernetes', 'CI/CD', 'REST / SOAP', 'Active Directory', 'Sanallaştırma', 'Windows Server', 'Linux', 'Güvenlik duvarı', 'WAF', 'NAC', 'SIEM', 'DLP', 'PAM', 'Yedekleme', 'Ağ yönetimi', 'ISO 27001', 'KVKK / GDPR', 'Sızma testi', 'Zafiyet yönetimi', 'Felaket kurtarma', 'BT denetimi', 'LLM / yapay zeka'];
const OGREN = {
  'Python': 'Log okuyup rapor çıkaran küçük bir araç yaz. Java bilen biri söz dizimini birkaç akşamda alır.',
  'Bulut (AWS / Azure)': 'Kimlik, ağ ve izinlerden başla. Azure tarafı Active Directory bilgisinin devamıdır.',
  'Terraform / Ansible': 'Ansible ile iki sunucuda aynı güvenlik ayarını uygula, sonucu ölç.',
  'PostgreSQL': 'Oracle bilgisi aktarılır. EXPLAIN ANALYZE ve indeks türlerine bak.',
  'PowerShell / Bash': 'Yama ve hesap denetimini betiğe dök, çıktıyı tablo olarak al.',
  'Makine öğrenmesi': 'Bir sınıflandırma problemini veri ayırmadan hata incelemesine kadar çöz.',
  'NIST / MITRE': 'Bildiğin bir güvenlik olayını ATT&CK teknikleriyle eşleştir.',
  'COBIT': 'COBIT 2019 hedeflerini ISO 27001 kontrolleriyle eşle.',
  'ITIL': 'Olay, sorun ve değişiklik yönetimini üç örnekle yaz.',
  'C# / .NET': 'ASP.NET Core ile küçük bir API yaz. Spring kavramları tanıdık gelir.',
  'Kafka / RabbitMQ': 'Docker ile Kafka aç, Spring Boot ile üretici ve tüketici yaz.',
  'Redis': 'Spring Cache arkasına Redis bağla, süre dolumunu dene.',
  'Elasticsearch': 'Örnek log indeksle, iki sorgu ve bir pano hazırla.',
  'Prometheus / Grafana': 'Bir Spring Boot uygulamasının ölçümlerini panoya taşı.',
  'Angular / Vue': 'React bilgini aktar, bileşen ve durum karşılıklarını çıkar.',
  'C++': 'Uzun iş. İlan C++ şart koşuyorsa öncelik verme.',
  'SAP': 'Modül adlarını ve ABAP\'ın yerini öğren.',
};
// Upwork'ün herkese açık arama sayfasında görünen iş sayıları. Arama gevşek eşleştirir, sayı üst sınırdır.
const UPWORK_GUN = '30 Aralık 2026';
const UPWORK = [
  ['ISO 27001 ve iç denetim', 'ISO 27001', 145, 'Belge hazırlama, boşluk analizi, bağımsız iç denetim'],
  ['SOC 2 uyumu', 'SOC 2 compliance', 175, 'ISO 27001 kontrolleriyle büyük ölçüde örtüşür'],
  ['Zafiyet taraması ve rapor', 'vulnerability assessment', 279, 'Tarama, yanlış alarm ayıklama, düzeltme planı'],
  ['Windows Server ve Active Directory', 'Windows Server Active Directory', 279, 'Microsoft 365, Entra ve Intune işleri çoğunlukta'],
  ['Güvenlik duvarı ve ağ', 'firewall network security', 194, 'VPN, kural düzenleme, küçük ofis kurulumu'],
  ['Yapay zeka güvenliği', 'AI security LLM red team', 101, 'LLM uygulamalarını sınama ve güvenlik incelemesi'],
  ['Java ve Spring Boot', 'Spring Boot', 92, 'Hata düzeltme, bakım, API geliştirme'],
];
const ULKE = { Belgium: 'Belçika', Germany: 'Almanya', Italy: 'İtalya', Netherlands: 'Hollanda', 'United Kingdom': 'Birleşik Krallık', Norway: 'Norveç', Denmark: 'Danimarka', Poland: 'Polonya', Portugal: 'Portekiz', Spain: 'İspanya', France: 'Fransa', Turkey: 'Türkiye', Türkiye: 'Türkiye', 'United States': 'ABD', 'United States of America': 'ABD', FI: 'Finlandiya', EE: 'Estonya', CA: 'Kanada', Ukraine: 'Ukrayna', Luxembourg: 'Lüksemburg', Greece: 'Yunanistan', Romania: 'Romanya', Estonia: 'Estonya', Latvia: 'Letonya', Lithuania: 'Litvanya', Switzerland: 'İsviçre', Hungary: 'Macaristan', Canada: 'Kanada', Bulgaria: 'Bulgaristan', Iceland: 'İzlanda', Slovakia: 'Slovakya', Finland: 'Finlandiya', Sweden: 'İsveç' };
const CIZIM = {
  ozet: 'M4 13h6V4H4zM14 20h6v-9h-6zM4 20h6v-3H4zM14 7h6V4h-6z', ilanlar: 'M8 6h12M8 12h12M8 18h12M4 6h.01M4 12h.01M4 18h.01', takip: 'M6 4h12v16l-6-4-6 4z',
  gelir: 'M3 12a9 9 0 1 0 18 0 9 9 0 1 0-18 0M15 9.2C14.500 8 13.400 7.500 12 7.500c-1.700 0-3 .9-3 2.200 0 3 6.200 1.500 6.200 4.600 0 1.300-1.400 2.200-3.200 2.200-1.500 0-2.700-.6-3.200-1.800M12 5.800v12.400',
  gelisim: 'M4 19V11M10 19V5M16 19v-6M21 19H3', ara: 'M10.500 4a6.500 6.500 0 1 0 0 13 6.500 6.500 0 0 0 0-13M15.500 15.500 20 20', kapat: 'M6 6l12 12M18 6 6 18', tamam: 'M5 12.500l4.500 4.500L19 7.500', dis: 'M8 16 17 7M9 7h8v8', ok: 'M9 5l7 7-7 7', geri: 'M15 5l-7 7 7 7', suz: 'M4 7h16M7 12h10M10 17h4',
};
const SAYFA = [['ozet', 'Özet'], ['ilanlar', 'İlanlar'], ['takip', 'Takip'], ['gelir', 'Upwork'], ['gelisim', 'Gelişim']];

const $ = id => document.getElementById(id);
const kucuk = s => (s || '').toLocaleLowerCase('tr-TR');
function h(tur, oz = {}, ...cocuk) {
  const e = document.createElement(tur);
  for (const [k, v] of Object.entries(oz)) {
    if (v == null || v === false) continue;
    if (k === 'class') e.className = v; else if (k === 'on') Object.entries(v).forEach(([o, f]) => e.addEventListener(o, f));
    else if (k === 'style') Object.assign(e.style, v); else if (k in e && k !== 'list') e[k] = v; else e.setAttribute(k, v);
  }
  e.append(...cocuk.flat(3).filter(c => c != null && c !== false));
  return e;
}
function ikon(ad) {
  const s = document.createElementNS('http://www.w3.org/2000/svg', 'svg'), p = document.createElementNS(s.namespaceURI, 'path');
  s.setAttribute('viewBox', '0 0 24 24'); s.setAttribute('class', 'ikon'); s.setAttribute('aria-hidden', 'true'); p.setAttribute('d', CIZIM[ad]); s.append(p); return s;
}
const dis = (url, ...c) => ({ href: /^https?:\/\//i.test(url || '') ? url : '#', target: '_blank', rel: 'noopener noreferrer' });
const oku = (k, y) => { try { return JSON.parse(localStorage.getItem(k)) ?? y; } catch { return y; } };
const yazDepo = (k, v) => { try { localStorage.setItem(k, JSON.stringify(v)); return true; } catch { bildir('Tarayıcı kaydetmeye izin vermiyor'); return false; } };
let bildirimSaat;
function bildir(m) { const b = $('bildirim'); b.textContent = m; b.classList.add('acik'); clearTimeout(bildirimSaat); bildirimSaat = setTimeout(() => b.classList.remove('acik'), 2600); }

let D, takip = oku('takip', {}), beceriler = new Set(oku('beceriler', VARSAYILAN));
const bugun = new Date(); bugun.setHours(0, 0, 0, 0);
const gunSay = s => s ? Math.round((new Date(s + 'T00:00') - bugun) / 864e5) : null;
const tarih = (s, o = { day: 'numeric', month: 'long' }) => new Date(s + 'T00:00').toLocaleDateString('tr-TR', o);

function duzelt(s) { // Kamu ilanlarında tamamı büyük harfle yazılmış ad ve başlıkları okunur yapar
  if (!s || s !== s.toLocaleUpperCase('tr-TR') || !/\s/.test(s)) return s;
  return kucuk(s).replace(/[^\s(\-/."“]+/g, w => /^(ve|ile|veya|için|de|da)$/.test(w) ? w : w[0].toLocaleUpperCase('tr-TR') + w.slice(1)).replace(/\bT\.c\./g, 'T.C.');
}
function konum(s) {
  if (!s) return '';
  const p = s.split(', ');
  if (p.length === 2 && ULKE[p[0]]) return `${p[1]}, ${ULKE[p[0]]}`;
  return [...new Set(p.flatMap(x => (ULKE[x] || duzelt(x)).split(' / ')))].join(', ');
}
const ROL = { 'Denetim ve bilgi güvenliği': 20, 'Sistem, ağ ve altyapı': 18, 'Kurumsal yazılım': 16 };
function uyum(i) { // 0-100. Rol yakınlığı + metinde geçen becerilerden kaçının seçili olduğu
  if (!i.uygun) return 0;
  const b = i.beceri || [], v = b.filter(x => beceriler.has(x)).length;
  let p = 45 + (ROL[i.rol] ?? 8) + (b.length ? 35 * (v / b.length) * Math.min(1, .4 + v / 6) : 10);
  if (i.yil > 6) p -= 12;
  return Math.round(Math.min(100, p));
}
const derece = p => p >= 82 ? ['Güçlü uyum', 'g'] : p >= 68 ? ['Orta uyum', 'o'] : ['Zayıf uyum', 'z'];
function hazirla() {
  for (const i of D.ilanlar) {
    i.kalan = gunSay(i.bit); const kamu = ALAN.kamu[1].includes(i.alan); i.k = kamu ? duzelt(i.kurum) : i.kurum; i.b = kamu ? duzelt(i.baslik) : i.baslik; i.y = konum(i.konum);
    i.ara = i.ara || kucuk([i.k, i.b, i.y, i.konum, i.kaynak, ...(i.beceri || []), ...(i.sertifika || [])].join(' '));
    i.puan = uyum(i); i.yeni = i.ilk && gunSay(i.ilk) >= -2;
  }
}
const acik = () => D.ilanlar.filter(i => i.kalan === null || i.kalan >= 0);
const oncelik = (a, b) => b.puan - a.puan || (a.kalan ?? 999) - (b.kalan ?? 999);
const yakin = (a, b) => (a.kalan ?? 9999) - (b.kalan ?? 9999) || b.puan - a.puan;

// Adres: #sayfa?alan=...&ilan=... Böylece telefonun geri tuşu ve bağlantı paylaşma çalışır
function rota() { const [s, q] = location.hash.slice(1).split('?'); return { sayfa: s || 'ozet', p: new URLSearchParams(q || '') }; }
function adres(sayfa, p = {}) { const q = new URLSearchParams(Object.entries(p).filter(([, v]) => v != null && v !== '')).toString(); return '#' + sayfa + (q ? '?' + q : ''); }
function param(degis, ekle = false) {
  const r = rota(); for (const [k, v] of Object.entries(degis)) v == null || v === '' ? r.p.delete(k) : r.p.set(k, v);
  const a = adres(r.sayfa, Object.fromEntries(r.p)); ekle ? history.pushState({ acildi: 1 }, '', a) : history.replaceState(history.state, '', a);
}

function kalanYazi(i) { return i.kalan === null ? 'Tarih yok' : i.kalan < 0 ? 'Kapandı' : i.kalan === 0 ? 'Bugün son' : i.kalan === 1 ? 'Yarın son' : i.kalan + ' gün'; }
function satir(i) {
  const [ad, c] = derece(i.puan), b = i.beceri || [], v = b.filter(x => beceriler.has(x)).length;
  return h('li', {}, h('a', { class: 'satir', href: '#', 'data-id': i.id, on: { click: e => { e.preventDefault(); ac(i.id); } } },
    h('b', {}, i.b), h('span', { class: 'k' }, [i.k, i.y].filter(Boolean).join(' · ')),
    h('span', { class: 'e' }, i.maas && h('span', { class: 'para' }, i.maas), i.yeni && h('span', { class: 'yeni' }, 'Yeni'), takip[i.id] && h('span', { class: 'yeni' }, DURUM[takip[i.id].d]),
      b.length > 0 && h('span', {}, `Beceri ${v}/${b.length}`), h('span', {}, ALAN_AD[i.alan])),
    h('span', { class: 's' }, h('span', { class: 'gun' + (i.kalan !== null && i.kalan <= 3 ? ' acil' : '') }, kalanYazi(i)), i.uygun && h('span', { class: 'uyum ' + c }, h('i'), ad))));
}
const liste = l => h('ul', { class: 'liste' }, l.map(satir));
const bas = (ad, a, yazi) => h('div', { class: 'bas' }, h('h2', {}, ad), a && h('a', { href: a }, yazi));

// Her filtre adreste durur (#ilanlar?kurum=BAYKAR|ROKETSAN). Aynı filtredeki seçimler "veya", farklı filtreler "ve" ile birleşir.
let filtreAcik = false;
const BOYUT = [25, 50, 100];
// Konum metni "Belgium, Brussels, Netherlands-The Hague" ya da "ELAZIĞ / MERKEZ, ERZURUM" gibi gelir; parçalayıp ülke ve şehre ayır.
const SEHIR_ULKE = { Darmstadt: 'Almanya', Paris: 'Fransa', Toulouse: 'Fransa', Brussels: 'Belçika' }, BOLGE = ['Occitanie', 'Zuid-Holland'];
const parca = i => (i.y || '').split(/, ?| \/ |(?<=^[A-Z]{2}|, [A-Z]{2}|Netherlands|Belgium|America)-/).map(x => x.trim()).filter(x => x && !BOLGE.includes(x));
const ulkeAdi = x => ULKE[x] || (Object.values(ULKE).includes(x) ? x : null);
const ulke = i => { if (!i.y) return 'Yer yazmıyor'; if (/uzaktan/i.test(i.y)) return 'Uzaktan'; const d = [...new Set(parca(i).map(x => ulkeAdi(x) || SEHIR_ULKE[x]).filter(Boolean))]; return d.length ? d : ALAN.yurtdisi[1].includes(i.alan) ? 'Diğer' : 'Türkiye'; };
const sehir = i => { const u = ulke(i); if (u === 'Türkiye') return [...new Set(parca(i).filter(x => SEHIR.has(kucuk(x))).map(x => kucuk(x).replace(/^./, c => c.toLocaleUpperCase('tr-TR'))))]; return Array.isArray(u) ? parca(i).filter(x => !ulkeAdi(x)) : []; };
const SEHIR = new Set('adana adıyaman afyonkarahisar ağrı aksaray amasya ankara antalya ardahan artvin aydın balıkesir bartın batman bayburt bilecik bingöl bitlis bolu burdur bursa çanakkale çankırı çorum denizli diyarbakır düzce edirne elazığ erzincan erzurum eskişehir gaziantep giresun gümüşhane hakkari hatay ığdır ısparta istanbul izmir kahramanmaraş karabük karaman kars kastamonu kayseri kilis kırıkkale kırklareli kırşehir kocaeli konya kütahya malatya manisa mardin mersin muğla muş nevşehir niğde ordu osmaniye rize sakarya samsun şanlıurfa siirt sinop sivas şırnak tekirdağ tokat trabzon tunceli uşak van yalova yozgat zonguldak'.split(' '));
const CALISMA = ['Uzaktan', 'Hibrit', 'Ofisten', 'Tam zamanlı', 'Yarı zamanlı', 'Sözleşmeli'];
const FILTRE = {
  kurum: { ad: 'Kurum', al: i => i.k },
  ulke: { ad: 'Ülke', al: ulke },
  sehir: { ad: 'Şehir', al: sehir },
  rol: { ad: 'Meslek alanı', al: i => i.rol },
  beceri: { ad: 'İstenen beceri', al: i => i.beceri || [], hepsi: true },
  sertifika: { ad: 'Sertifika', al: i => i.sertifika || [] },
  calisma: { ad: 'Çalışma şekli', al: i => CALISMA.filter(c => (i.etiketler || []).some(e => e.startsWith(c)) || (c === 'Uzaktan' && /uzaktan/i.test(i.y))) },
  uyum: { ad: 'Bana uyumu', tek: true, sabit: { guclu: 'Güçlü', orta: 'Orta ve üstü' }, uy: (i, v) => i.puan >= (v === 'guclu' ? 82 : 68) },
  gun: { ad: 'Son başvuru', tek: true, sabit: { 3: '3 gün içinde', 7: '7 gün içinde', 14: '14 gün içinde', 30: '30 gün içinde', yok: 'Tarih yazmıyor' }, uy: (i, v) => v === 'yok' ? i.kalan === null : i.kalan !== null && i.kalan <= +v },
  yil: { ad: 'Deneyim', tek: true, sabit: { 2: 'En çok 2 yıl isteyen', 5: 'En çok 5 yıl isteyen', yok: 'Yıl yazmıyor' }, uy: (i, v) => v === 'yok' ? !i.yil : i.yil <= +v },
  yeni: { ad: 'Eklenme', tek: true, sabit: { 1: 'Son 3 gün', 7: 'Son 7 gün', 30: 'Son 30 gün' }, uy: (i, v) => i.ilk && gunSay(i.ilk) >= (v === '1' ? -2 : -v) },
  ucret: { ad: 'Ücret', tek: true, sabit: { var: 'Ücreti yazan' }, uy: i => !!i.maas },
  takip: { ad: 'Takip durumu', tek: true, sabit: { yok: 'Henüz işaretlemediklerim', ...DURUM }, uy: (i, v) => v === 'yok' ? !takip[i.id] : takip[i.id]?.d === v },
  kaynak: { ad: 'Kaynak site', al: i => i.kaynak },
  tarih: { gizli: true, tek: true, uy: (i, v) => i.bit === v, etiket: v => tarih(v) + ' son gün' },
};
const degerler = (r, k) => (r.get(k) || '').split('|').filter(Boolean);
function uyar(i, r, haric) { // haric: o filtreyi sayma, seçeneklerin yanındaki sayılar böyle bulunur
  if (r.get('bilisim') && !i.uygun) return false;
  const a = r.get('alan'); if (haric !== 'alan' && a && !ALAN[a]?.[1].includes(i.alan)) return false;
  if (!kucuk(r.get('q')).trim().split(/\s+/).every(x => i.ara.includes(x))) return false;
  return Object.entries(FILTRE).every(([k, f]) => { const v = k === haric ? [] : degerler(r, k); if (!v.length) return true; if (f.uy) return v.some(x => f.uy(i, x)); const d = [f.al(i)].flat(); return f.hepsi ? v.every(x => d.includes(x)) : v.some(x => d.includes(x)); });
}
const SIRA = { '': ['Bana en uygun', oncelik], bit: ['Son günü yakın', yakin], yeni: ['Yeni eklenen', (a, b) => (b.ilk || '').localeCompare(a.ilk || '') || oncelik(a, b)], kurum: ['Kurum adına göre', (a, b) => a.k.localeCompare(b.k, 'tr') || a.b.localeCompare(b.b, 'tr')] };
const sayfaAdi = () => { const r = rota(); return (CIZ[r.sayfa] ? r.sayfa : 'ozet') + '?' + new URLSearchParams([...r.p].filter(([k]) => k !== 'ilan')); };
function sayfalar(no, son, adet, git) {
  const goster = [...new Set([1, no - 1, no, no + 1, son])].filter(n => n >= 1 && n <= son), d = [];
  goster.forEach((n, x) => { if (x && n - goster[x - 1] > 1) d.push(h('span', { class: 'ara-nokta', 'aria-hidden': 'true' }, '…')); d.push(h('button', { type: 'button', 'aria-label': 'Sayfa ' + n, 'aria-current': n === no ? 'page' : null, on: { click: () => git({ s: n > 1 ? n : null }) } }, String(n))); });
  return h('div', { class: 'sayfalama' }, son > 1 && h('nav', { 'aria-label': 'Sayfalar' }, h('button', { type: 'button', class: 'yon', disabled: no === 1, 'aria-label': 'Önceki sayfa', on: { click: () => git({ s: no > 2 ? no - 1 : null }) } }, ikon('geri')), d, h('button', { type: 'button', class: 'yon', disabled: no === son, 'aria-label': 'Sonraki sayfa', on: { click: () => git({ s: no + 1 }) } }, ikon('ok'))),
    h('label', {}, 'Sayfada ', h('select', { class: 'sec', on: { change: e => git({ adet: +e.target.value === BOYUT[0] ? null : e.target.value, s: null }) } }, BOYUT.map(n => h('option', { value: n, selected: n === adet }, n + ' ilan')))));
}

const CIZ = {
  ozet() {
    const l = acik(), u = l.filter(i => i.uygun), hafta = u.filter(i => i.kalan !== null && i.kalan <= 7), yeni = l.filter(i => i.yeni);
    const rakam = (n, ad, a) => h('a', { href: a }, h('b', {}, String(n)), h('span', {}, ad));
    return [h('h1', {}, 'Özet'), h('p', { class: 'alt-yazi' }, `Son tarama ${new Date(D.zaman).toLocaleString('tr-TR', { day: 'numeric', month: 'long', hour: '2-digit', minute: '2-digit' })}. `, h('a', { href: '#kaynaklar' }, 'Kaynakların durumu')),
      h('div', { class: 'rakam' }, rakam(l.length, 'Açık ilan', '#ilanlar'), rakam(u.length, 'Bilişim ilanı', adres('ilanlar', { bilisim: 1 })), rakam(hafta.length, 'Bu hafta kapanıyor', adres('ilanlar', { bilisim: 1, gun: 7, sira: 'bit' })), rakam(yeni.length, 'Son 3 günde eklendi', adres('ilanlar', { yeni: 1 }))),
      bas('Sana en uygun', adres('ilanlar', { bilisim: 1 }), 'Tümünü gör'), liste([...u].sort(oncelik).slice(0, 6)),
      h('div', { class: 'iki' }, h('section', {}, bas('Yaklaşan son günler', adres('ilanlar', { bilisim: 1, sira: 'bit' }), 'Tümünü gör'), liste(u.filter(i => i.kalan !== null).sort(yakin).slice(0, 5))),
        h('section', {}, bas('Önümüzdeki 30 gün'), takvim(u), bas('En çok istenen beceriler', '#gelisim', 'Ayrıntı'), h('div', { class: 'kart' }, cubuklar(sayim(u, 'beceri').slice(0, 8)))))];
  },
  ilanlar(p) {
    const sonuc = h('div', { class: 'ilan-duzen' }), seg = h('div', { class: 'segment', role: 'group', 'aria-label': 'Alan' }), panel = h('div', { class: 'filtreler', id: 'filtreler', hidden: !filtreAcik }), dugme = h('button', { type: 'button', class: 'dugme filtre-dugme', 'aria-expanded': String(filtreAcik), 'aria-controls': 'filtreler', on: { click: () => { filtreAcik = !filtreAcik; panel.hidden = !filtreAcik; dugme.setAttribute('aria-expanded', filtreAcik); } } });
    const degis = d => { param({ ...d, s: null }); ciz(); };
    const ciz = () => {
      const r = rota().p, temel = acik(), l = temel.filter(i => uyar(i, r)), hep = temel.filter(i => uyar(i, r, 'alan')), s = r.get('sira');
      l.sort(SIRA[s]?.[1] || oncelik);
      seg.replaceChildren(...[['', 'Hepsi', hep.length], ...Object.entries(ALAN).map(([k, [ad, d]]) => [k, ad, hep.filter(i => d.includes(i.alan)).length])].map(([k, ad, n]) =>
        h('button', { type: 'button', 'aria-pressed': String((r.get('alan') || '') === k), on: { click: () => degis({ alan: k }) } }, ad, h('small', {}, String(n)))));
      const secili = Object.keys(FILTRE).flatMap(k => degerler(r, k).map(v => [k, v]));
      dugme.replaceChildren(ikon('suz'), 'Filtreler' + (secili.length ? ` (${secili.length})` : ''));
      const odak = document.activeElement?.closest?.('.filtreler') ? document.activeElement.dataset.f : null;
      panel.replaceChildren(h('div', { class: 'filtre-izgara' }, Object.entries(FILTRE).filter(([, f]) => !f.gizli).map(([k, f]) => {
        const say = new Map(), sec = degerler(r, k); if (f.al) temel.filter(i => uyar(i, r, k)).forEach(i => new Set([f.al(i)].flat()).forEach(v => v != null && v !== '' && say.set(String(v), (say.get(String(v)) || 0) + 1)));
        const ops = f.sabit ? Object.keys(f.sabit).map(v => [v, temel.filter(i => uyar(i, r, k) && f.uy(i, v)).length]) : [...say].sort((x, y) => y[1] - x[1] || x[0].localeCompare(y[0], 'tr'));
        const e = h('select', { 'data-f': k, on: { change: e => e.target.value && degis({ [k]: f.tek ? e.target.value : [...sec, e.target.value].join('|') }) } }, h('option', { value: '' }, sec.length && !f.tek ? 'Bir tane daha ekle' : 'Hepsi'), ops.filter(([v, n]) => (n || sec.includes(v)) && (f.tek || !sec.includes(v))).map(([v, n]) => h('option', { value: v, selected: f.tek && sec.includes(v) }, `${f.sabit?.[v] || v} (${n})`)));
        if (f.tek) e.addEventListener('change', x => x.target.value || degis({ [k]: null }));
        return h('label', {}, h('span', {}, f.ad), e);
      })));
      if (odak) panel.querySelector(`[data-f="${odak}"]`)?.focus({ preventScroll: true });
      const adet = BOYUT.includes(+r.get('adet')) ? +r.get('adet') : BOYUT[0], son = Math.max(1, Math.ceil(l.length / adet)), no = Math.min(son, Math.max(1, +r.get('s') || 1)), ilk = (no - 1) * adet;
      sonuc.replaceChildren(h('p', { class: 'sonuc', role: 'status' }, l.length > adet ? `${l.length} ilandan ${ilk + 1}-${Math.min(ilk + adet, l.length)} arası` : `${l.length} ilan`),
        secili.length ? h('div', { class: 'cipler secili' }, secili.map(([k, v]) => { const ad = FILTRE[k].etiket?.(v) || FILTRE[k].sabit?.[v] || v; return h('button', { type: 'button', class: 'cip var', 'aria-label': ad + ' filtresini kaldır', on: { click: () => degis({ [k]: degerler(r, k).filter(x => x !== v).join('|') }) } }, ad, ikon('kapat')); }), h('button', { type: 'button', class: 'cip', on: { click: () => degis(Object.fromEntries(Object.keys(FILTRE).map(k => [k, null]))) } }, 'Hepsini kaldır')) : '',
        l.length ? liste(l.slice(ilk, ilk + adet)) : h('div', { class: 'kart bos' }, h('h3', {}, 'Bu aramaya uyan ilan yok'), h('p', {}, 'Daha kısa bir kelime dene ya da filtreleri kaldır.'), h('button', { type: 'button', class: 'dugme', on: { click: () => { location.hash = '#ilanlar'; cizSayfa(); } } }, 'Filtreleri temizle')),
        l.length > BOYUT[0] ? sayfalar(no, son, adet, d => { param(d, 's' in d); acikSayfa = sayfaAdi(); ciz(); scrollTo({ top: sonuc.getBoundingClientRect().top + scrollY - document.querySelector('.arac').offsetHeight - 12 }); }) : '');
      acikSayfa = sayfaAdi(); isaretle();
    };
    const sayfa = [h('h1', {}, 'İlanlar'), h('div', { class: 'arac' },
      h('div', { class: 'ara-sira' }, h('div', { class: 'ara' }, ikon('ara'), h('input', { type: 'search', placeholder: 'Unvan, kurum, şehir veya beceri ara', 'aria-label': 'İlanlarda ara', value: p.get('q') || '', autocomplete: 'off', on: { input: e => degis({ q: e.target.value }) } })), dugme), seg),
      panel, h('div', { class: 'secenek' }, h('label', { class: 'anahtar' }, h('input', { type: 'checkbox', role: 'switch', checked: !!p.get('bilisim'), on: { change: e => degis({ bilisim: e.target.checked ? 1 : null }) } }), 'Yalnız bilişim'), h('span', { class: 'bosluk' }),
        h('select', { class: 'sec', 'aria-label': 'Sıralama', on: { change: e => degis({ sira: e.target.value }) } }, Object.entries(SIRA).map(([v, [a]]) => h('option', { value: v, selected: (p.get('sira') || '') === v }, a)))), sonuc];
    ciz(); return sayfa;
  },
  takip() {
    const l = Object.entries(takip).map(([id, t]) => { const i = D.ilanlar.find(x => x.id === id); return { ...(i || { ...t.s, id, k: t.s.kurum, b: t.s.baslik, kalan: gunSay(t.s.bit), puan: 0 }), t }; });
    const aktar = h('div', { class: 'dugmeler' }, h('button', { type: 'button', class: 'dugme', on: { click: kopyala } }, 'Diğer cihaza aktar'));
    if (!l.length) return [h('h1', {}, 'Takip'), h('div', { class: 'kart bos', style: { marginTop: '24px' } }, h('h3', {}, 'Henüz kaydettiğin ilan yok'), h('p', {}, 'Bir ilanı aç ve Kaydettim düğmesine bas. Başvuru aşamasını ve notunu burada görürsün.'), h('a', { class: 'dugme ana', href: '#ilanlar' }, 'İlanlara git'))];
    return [h('h1', {}, 'Takip'), h('p', { class: 'alt-yazi' }, 'Kayıtların yalnız bu tarayıcıda durur. Telefona geçirmek için aktarma bağlantısını kopyala ve telefonda aç.'), aktar,
      h('div', { class: 'sutunlar' }, Object.entries(DURUM).map(([k, ad]) => { const g = l.filter(x => x.t.d === k).sort(yakin); return h('section', {}, h('h2', {}, `${ad} (${g.length})`), g.length ? liste(g) : h('p', { class: 'kart sonuc' }, 'Bu aşamada ilan yok')); }))];
  },
  gelir() {
    const l = acik().filter(i => ALAN.ekis[1].includes(i.alan)).sort((a, b) => !!b.maas - !!a.maas || oncelik(a, b));
    return [h('h1', {}, 'Upwork ve ek gelir'), h('p', { class: 'alt-yazi' }, 'Aramaya dokununca Upwork en yeni işlerle açılır. İlk 24 saatte açılmış, ödemesi doğrulanmış müşterilere öncelik ver.'),
      bas('Hazır Upwork aramaları'), h('ul', { class: 'tablo' }, UPWORK.map(([ad, q, n, ne]) => h('li', {}, h('a', { class: 'orta', ...dis('https://www.upwork.com/nx/search/jobs/?sort=recency&q=' + encodeURIComponent(q)) }, h('h3', {}, ad), h('p', {}, ne)), h('span', { class: 'sag' }, n + ' iş'), h('span', { class: 'ok' }, ikon('dis'))))),
      h('p', { class: 'sonuc', style: { marginTop: '10px' } }, `İş sayıları ${UPWORK_GUN} tarihinde aramada görünen sayılardır.`),
      h('div', { class: 'bas' }, h('h2', {}, 'Diğer sitelerdeki uzaktan işler'), h('a', { href: adres('ilanlar', { alan: 'ekis' }) }, `${l.length} işin tümü`)), l.length ? liste(l.slice(0, 15)) : h('p', { class: 'kart bos' }, 'Şu an açık uzaktan iş yok. Tarama günde birkaç kez yenilenir.')];
  },
  gelisim() {
    const u = acik().filter(i => i.uygun), b = sayim(u, 'beceri'), s = sayim(u, 'sertifika'), okunan = u.filter(i => i.beceri).length, eksik = b.filter(([k]) => !beceriler.has(k));
    const hepsi = [...new Set([...VARSAYILAN, ...b.map(x => x[0])])].sort((x, y) => x.localeCompare(y, 'tr'));
    return [h('h1', {}, 'Gelişim'), h('p', { class: 'alt-yazi' }, `Metni okunabilen ${okunan} bilişim ilanında hangi becerilerin geçtiği. Bir beceriye dokununca onu isteyen ilanlar açılır.`),
      h('div', { class: 'iki' }, h('section', {}, bas('İlanların istediği beceriler'), h('div', { class: 'kart' }, h('div', { class: 'aciklama' }, h('span', {}, h('i', { class: 'var' }), 'Sende var'), h('span', {}, h('i'), 'Geliştirilecek')), cubuklar(b.slice(0, 18)))),
        h('section', {}, bas('Önce bunları geliştir'), h('ul', { class: 'tablo' }, eksik.slice(0, 6).map(([k, n]) => h('li', {}, h('div', { class: 'orta' }, h('h3', {}, k), OGREN[k] && h('p', {}, OGREN[k])), h('a', { class: 'sag', href: adres('ilanlar', { beceri: k, bilisim: 1 }) }, n + ' ilan')))),
          bas('İlanlarda adı geçen sertifikalar'), h('ul', { class: 'tablo' }, s.map(([k, n]) => h('li', {}, h('h3', { class: 'orta' }, k), h('a', { class: 'sag', href: adres('ilanlar', { sertifika: k, bilisim: 1 }) }, n + ' ilan')))),
          bas('İngilizce'), h('ul', { class: 'tablo' }, h('li', {}, h('a', { class: 'orta', ...dis('https://ryleak.github.io/eng-study/') }, h('h3', {}, 'Ulter ile çalış'), h('p', {}, 'İş ve Kariyer İngilizcesi, Konuşma Sprinti ve IELTS programları')), h('span', { class: 'ok' }, ikon('dis')))))),
      bas('Becerilerim'), h('div', { class: 'kart' }, h('p', { class: 'sonuc' }, 'Sende olanları seç. Uyum hesabı hemen yenilenir, seçim bu tarayıcıda kalır.'), h('div', { class: 'cipler' }, hepsi.map(k => {
        const d = h('button', { type: 'button', class: 'cip' + (beceriler.has(k) ? ' var' : ''), 'aria-pressed': String(beceriler.has(k)), on: { click: () => { beceriler.has(k) ? beceriler.delete(k) : beceriler.add(k); yazDepo('beceriler', [...beceriler]); hazirla(); const y = scrollY; cizSayfa(); scrollTo(0, y); [...document.querySelectorAll('button.cip')].find(x => x.dataset.b === k)?.focus({ preventScroll: true }); } } }, beceriler.has(k) && ikon('tamam'), k); d.dataset.b = k; return d; })))];
  },
  kaynaklar() {
    const D_ = { calisiyor: 'Okunuyor', yerel: 'Bilgisayardan geliyor', bakildi: 'Gözle bakıldı', elle: 'Elle bakılmalı', bozuk: 'Son taramada okunamadı' }, S = Object.keys(D_);
    return [h('h1', {}, 'Kaynaklar'), h('p', { class: 'alt-yazi' }, 'İlanların okunduğu siteler. Otomatik okumaya izin vermeyenlerin bağlantısına dokunup elle bakabilirsin.'),
      S.map(d => { const g = D.kaynaklar.filter(k => k.durum === d); return g.length ? [bas(`${D_[d]} (${g.length})`), h('ul', { class: 'tablo' }, g.map(k => h('li', {}, h('a', { class: 'orta', ...dis(k.url) }, h('h3', {}, k.ad), k.mesaj && h('p', {}, k.mesaj)), k.adet != null && h('span', { class: 'sag' }, k.adet + ' ilan'), h('span', { class: 'ok' }, ikon('dis')))))] : ''; })];
  },
};
function sayim(l, alan) { const s = {}; l.forEach(i => (i[alan] || []).forEach(b => s[b] = (s[b] || 0) + 1)); return Object.entries(s).sort((a, b) => b[1] - a[1] || a[0].localeCompare(b[0], 'tr')); }
function cubuklar(l) {
  const en = l[0]?.[1] || 1;
  return h('ul', { class: 'cubuk' }, l.map(([k, n]) => h('li', { title: `${k}: ${n} ilan, ${beceriler.has(k) ? 'sende var' : 'geliştirilecek'}` }, h('a', { href: adres('ilanlar', { beceri: k, bilisim: 1 }), 'aria-label': `${k}, ${n} ilan, ${beceriler.has(k) ? 'sende var' : 'geliştirilecek'}` }, k), h('span', { class: 'iz' }, h('i', { class: beceriler.has(k) ? 'var' : '', style: { width: n / en * 100 + '%' } })), h('span', { class: 'n' }, String(n)))));
}
function takvim(l) {
  const g = Array.from({ length: 30 }, (_, n) => { const t = new Date(bugun); t.setDate(t.getDate() + n); return { n, iso: `${t.getFullYear()}-${String(t.getMonth() + 1).padStart(2, '0')}-${String(t.getDate()).padStart(2, '0')}`, adet: l.filter(i => i.kalan === n).length }; });
  const en = Math.max(1, ...g.map(x => x.adet)), top = g.reduce((a, x) => a + x.adet, 0), yazi = h('p', { class: 'okuma', 'aria-live': 'off' }), ilk = () => yazi.replaceChildren(h('b', {}, `${top} bilişim ilanı`), ' bu sürede kapanıyor');
  const goster = x => yazi.replaceChildren(h('b', {}, tarih(x.iso, { day: 'numeric', month: 'long', weekday: 'long' })), `: ${x.adet} ilanın son günü`); ilk();
  return h('div', { class: 'kart' }, yazi, h('div', { class: 'takvim', on: { pointerleave: ilk } }, g.map(x => h('button', { type: 'button', tabIndex: x.adet ? 0 : -1, 'aria-label': `${tarih(x.iso)}: ${x.adet} ilan`, on: { pointerenter: () => goster(x), focus: () => goster(x), click: () => x.adet && (location.hash = adres('ilanlar', { bilisim: 1, tarih: x.iso })) } }, h('i', { class: x.adet ? '' : 'sifir', style: { height: x.adet / en * 100 + '%' } })))),
    h('div', { class: 'eksen' }, h('span', {}, 'Bugün'), h('span', {}, tarih(g[15].iso)), h('span', {}, tarih(g[29].iso))));
}

// ---- Ayrıntı sayfası: sürüklenebilir, yarıda yakalanabilir yay hareketi
const darMi = matchMedia('(max-width:1179px)'), sakin = matchMedia('(prefers-reduced-motion:reduce)');
let y = 0, hiz = 0, kare = 0, onceki;
const yukseklik = () => $('detay').offsetHeight || 1;
function koy(v) { y = v; $('detay').style.transform = darMi.matches ? `translateY(${v}px)` : ''; $('perde').style.opacity = darMi.matches ? .42 * Math.max(0, 1 - v / yukseklik()) : 0; }
function yay(hedef, v0, bitti) {
  cancelAnimationFrame(kare); hiz = v0;
  if (sakin.matches || !darMi.matches) { koy(hedef); bitti?.(); return; }
  const w = 2 * Math.PI / .34; let t = performance.now(); // kritik sönüm, 0.34 sn tepki
  const adim = s => { let kalan = Math.min(1, Math.max(0, s - t) / 1000), v = y; t = s; while (kalan > 0) { const dt = Math.min(.008, kalan); kalan -= dt; hiz += (-w * w * (v - hedef) - 2 * w * hiz) * dt; v += hiz * dt; } koy(v); if (Math.abs(y - hedef) < .5 && Math.abs(hiz) < 8) { koy(hedef); bitti?.(); } else kare = requestAnimationFrame(adim); };
  kare = requestAnimationFrame(adim);
}
function surukle(tut) {
  let bas0, y0, iz;
  tut.addEventListener('pointerdown', e => { if (!darMi.matches) return; cancelAnimationFrame(kare); tut.setPointerCapture(e.pointerId); bas0 = e.clientY; y0 = y; iz = [[e.timeStamp, e.clientY]]; });
  tut.addEventListener('pointermove', e => { if (bas0 == null) return; const d = y0 + e.clientY - bas0, b = yukseklik(); koy(d < 0 ? -(-d * b * .55) / (b + .55 * -d) : d); iz.push([e.timeStamp, e.clientY]); iz = iz.slice(-5); });
  const birak = () => { if (bas0 == null) return; bas0 = null; const [a, b] = [iz[0], iz.at(-1)], v = b[0] > a[0] ? (b[1] - a[1]) / (b[0] - a[0]) * 1000 : 0; y + v / 1000 * .99 / .01 > yukseklik() * .4 ? kapat(v) : yay(0, v); };
  tut.addEventListener('pointerup', birak); tut.addEventListener('pointercancel', birak);
}
function ac(id) { onceki = document.activeElement; const yeni = !rota().p.get('ilan'); param({ ilan: id }, yeni); goster(); }
function kapat(v = 0) { if (history.state?.acildi) { kapat.hiz = v; history.back(); } else { param({ ilan: null }); gizle(v); } }
function isaretle() { const id = rota().p.get('ilan'); document.querySelectorAll('.satir').forEach(s => s.dataset.id === id ? s.setAttribute('aria-current', 'true') : s.removeAttribute('aria-current')); }
function gizle(v = 0) {
  const d = $('detay'); isaretle(); if (d.hidden) return; document.body.classList.remove('ayrinti-acik');
  $('menu').inert = $('icerik').inert = false;
  yay(yukseklik(), v, () => { d.hidden = $('perde').hidden = true; }); if (onceki?.isConnected) onceki.focus({ preventScroll: true });
}
function goster() {
  const id = rota().p.get('ilan'), d = $('detay'); if (!id) return gizle(kapat.hiz || 0);
  const i = D.ilanlar.find(x => x.id === id) || (takip[id] && { ...takip[id].s, id, k: takip[id].s.kurum, b: takip[id].s.baslik, kalan: gunSay(takip[id].s.bit), puan: 0 }); if (!i) { param({ ilan: null }); return gizle(); }
  const kapali = d.hidden, tut = h('div', { class: 'tut' }), bec = i.beceri || [], [ad, c] = derece(i.puan), t = takip[id];
  const durumlar = h('div', { class: 'durum', role: 'group', 'aria-label': 'Başvuru aşaması' }, Object.entries(DURUM).map(([k, a]) => h('button', { type: 'button', 'aria-pressed': String(t?.d === k), on: { click: e => {
    if (takip[id]?.d === k) { delete takip[id]; bildir('Takipten çıkarıldı'); } else { takip[id] = { not: '', ...takip[id], d: k, z: Date.now(), s: { kurum: i.k, baslik: i.b, url: i.url, bit: i.bit, alan: i.alan } }; bildir(a + ' olarak işaretlendi'); }
    yazDepo('takip', takip); menu(); const ust = d.querySelector('.ic').scrollTop; const s = rota().sayfa; if (s === 'takip' || s === 'ilanlar') { const yy = scrollY; cizSayfa(false); scrollTo(0, yy); } goster(); d.querySelector('.ic').scrollTop = ust; [...d.querySelectorAll('.durum button')][Object.keys(DURUM).indexOf(k)].focus({ preventScroll: true });
  } } }, a)));
  const bilgi = [['Son gün', i.bit ? `${tarih(i.bit, { day: 'numeric', month: 'long', year: 'numeric' })}${i.saat ? ', saat ' + i.saat : ''} (${kucuk(kalanYazi(i))})` : 'İlanda yazmıyor'], ['Yer', i.y], ['Ücret', i.maas], ['Deneyim', i.yil && `En az ${i.yil} yıl geçiyor`], ['Güvenlik belgesi', i.belge && 'İsteniyor'], ['Tür', (i.etiketler || []).join(', ')], ['Alan', ALAN_AD[i.alan]], ['Kaynak', i.kaynak]].filter(x => x[1]);
  d.replaceChildren(tut, h('button', { type: 'button', class: 'kapat', 'aria-label': 'Kapat', on: { click: () => kapat() } }, h('span', {}, ikon('kapat'))), h('div', { class: 'ic' },
    h('h2', {}, i.b), h('p', { class: 'alt-yazi' }, i.k), i.uygun && h('p', { class: 'uyum ' + c, style: { marginTop: '10px' } }, h('i'), `${ad}, 100 üzerinden ${i.puan}`),
    h('div', { class: 'dugmeler' }, h('a', { class: 'dugme ana', ...dis(i.url) }, 'İlanı aç', ikon('dis'))), h('h3', {}, 'Takip'), durumlar,
    t && [h('h3', { id: 'notad' }, 'Notum'), h('textarea', { 'aria-labelledby': 'notad', placeholder: 'Görüşülen kişi, istenen belge, sonraki adım', value: t.not || '', on: { input: e => { takip[id].not = e.target.value.slice(0, 4000); yazDepo('takip', takip); } } })],
    h('dl', { class: 'bilgi' }, bilgi.map(([a, b]) => [h('dt', {}, a), h('dd', {}, b)])),
    bec.length > 0 && [h('h3', {}, 'İlanda geçen beceriler'), h('div', { class: 'cipler' }, [...bec].sort((a, b) => beceriler.has(b) - beceriler.has(a)).map(b => h('span', { class: 'cip' + (beceriler.has(b) ? ' var' : '') }, beceriler.has(b) && ikon('tamam'), b))), bec.some(b => !beceriler.has(b)) && h('p', { class: 'sonuc', style: { marginTop: '10px' } }, 'İşaretsiz olanlar senin listende yok.')],
    i.sertifika && [h('h3', {}, 'Adı geçen sertifikalar'), h('div', { class: 'cipler' }, i.sertifika.map(s => h('span', { class: 'cip' }, s)))],
    i.uygun && !bec.length && h('p', { class: 'sonuc', style: { marginTop: '20px' } }, 'Beceri listesi bu kaynakta okunamadı. Şartları ilandan kontrol et.')));
  surukle(tut); surukle(d.querySelector('h2')); d.hidden = $('perde').hidden = false; document.body.classList.add('ayrinti-acik'); isaretle();
  $('menu').inert = $('icerik').inert = darMi.matches;
  if (kapali) { koy(darMi.matches ? yukseklik() : 0); yay(0, 0); d.focus({ preventScroll: true }); }
}

// ---- Cihazlar arası aktarma: bağlantının # sonrası sunucuya gitmez
const b64 = s => btoa(String.fromCharCode(...new TextEncoder().encode(s))).replace(/\+/g, '-').replace(/\//g, '_').replace(/=+$/, '');
const b64c = s => new TextDecoder().decode(Uint8Array.from(atob(s.replace(/-/g, '+').replace(/_/g, '/')), c => c.charCodeAt(0)));
async function kopyala() {
  const a = location.href.split('#')[0] + '#aktar?v=' + b64(JSON.stringify({ takip, beceriler: [...beceriler] }));
  try { await navigator.clipboard.writeText(a); bildir('Bağlantı kopyalandı. Notların da içinde, yalnız kendine gönder.'); } catch { bildir('Kopyalanamadı. Tarayıcı izin vermedi.'); }
}
function aktar(v) {
  try {
    const g = JSON.parse(b64c(v)); let n = 0;
    for (const [id, t] of Object.entries(g.takip || {})) if (DURUM[t?.d] && t.s && typeof t.s.baslik === 'string' && !((takip[id]?.z || 0) >= (t.z || 0))) { takip[id] = { d: t.d, not: String(t.not || '').slice(0, 4000), z: +t.z || 0, s: { kurum: String(t.s.kurum || ''), baslik: t.s.baslik, url: String(t.s.url || ''), bit: /^\d{4}-\d\d-\d\d$/.test(t.s.bit) ? t.s.bit : null, alan: String(t.s.alan || '') } }; n++; }
    if (Array.isArray(g.beceriler)) { beceriler = new Set(g.beceriler.filter(x => typeof x === 'string').slice(0, 100)); yazDepo('beceriler', [...beceriler]); }
    yazDepo('takip', takip); bildir(n ? `${n} kayıt aktarıldı` : 'Kayıtlar zaten güncel');
  } catch { bildir('Aktarma bağlantısı okunamadı. Yeniden kopyala.'); }
  history.replaceState(null, '', '#takip');
}

function menu() {
  const s = rota().sayfa, say = { ilanlar: acik().length, takip: Object.keys(takip).length || '' };
  $('menu').replaceChildren(h('p', { class: 'ad' }, 'Bilişim ilanları'), ...SAYFA.map(([k, ad]) => h('a', { href: '#' + k, 'aria-current': s === k ? 'page' : null }, ikon(k), ad, say[k] ? h('span', { class: 'sayi' }, String(say[k])) : '')), h('div', { class: 'alt' }, h('a', { href: '#kaynaklar' }, 'Kaynaklar')));
}
let acikSayfa;
function cizSayfa(yukari = true) {
  let r = rota(); if (r.sayfa === 'aktar') { aktar(r.p.get('v') || ''); hazirla(); r = rota(); }
  const s = CIZ[r.sayfa] ? r.sayfa : 'ozet'; acikSayfa = sayfaAdi();
  $('icerik').replaceChildren(...CIZ[s](r.p).flat(3).filter(Boolean)); document.title = (SAYFA.find(x => x[0] === s)?.[1] || 'Kaynaklar') + ' · Bilişim ilanları'; menu(); isaretle(); if (yukari) scrollTo(0, 0);
}
function gez() { if (sayfaAdi() !== acikSayfa) cizSayfa(); goster(); kapat.hiz = 0; }
addEventListener('popstate', gez); addEventListener('hashchange', gez);
addEventListener('keydown', e => { if (e.key === 'Escape' && !$('detay').hidden) kapat(); });
$('perde').addEventListener('click', () => kapat());
document.querySelector('.atla').addEventListener('click', e => { e.preventDefault(); $('icerik').focus(); });
darMi.addEventListener('change', () => { if (!$('detay').hidden) { koy(0); $('menu').inert = $('icerik').inert = darMi.matches; } });

async function yukle() {
  const c = await fetch('ilanlar.json', { cache: 'no-cache' }); if (!c.ok) throw 0; D = await c.json(); hazirla();
}
yukle().then(() => { cizSayfa(); goster(); }).catch(e => { console.error(e); $('icerik').replaceChildren(h('div', { class: 'kart bos' }, h('h3', {}, 'İlanlar yüklenemedi'), h('p', {}, 'İnternet bağlantını kontrol edip yeniden dene.'), h('button', { type: 'button', class: 'dugme ana', on: { click: () => location.reload() } }, 'Yeniden dene'))); });
// Uygulama arka planda uzun kaldıysa dönünce listeyi tazele
let son = Date.now(); document.addEventListener('visibilitychange', () => { if (!document.hidden && Date.now() - son > 18e5 && $('detay').hidden) { son = Date.now(); yukle().then(() => cizSayfa(false)).catch(() => {}); } });
