# A-CAD — çalışma kuralları ve hafıza notları

Bu dosya, bu depoda çalışan her Claude oturumunun ilk okuduğu kalıcı nottur. Kullanıcı: Ahmet Ataş (harita / hakediş, Kastamonu Maslak).

## Kullanıcının temel kuralları
- Çalışanı bozma; iyileştir, geliştir. Orijinal yazı, renk, çizgi tipi, şablon ve kesit şekli korunur.
- Hata yapmadan, doğru veriyle; veri akışı hızlı, anlaşılır, modern olmalı. Donma / kasma olmamalı.
- Her değişiklik gerçek dosyayla test edilir (Playwright + kullanıcının NCZ/KSE dosyaları), sonra commit + push.
- `users.json` / `users-2.json` ve kişisel veri asla commit edilmez. Push öncesi `git fetch` (kullanıcı da aynı depoya yazıyor).
- Commit: kullanıcı adı "A-CAD Claude" <noreply@anthropic.com>; sonda Co-Authored-By satırı.
- Her yayında `sw.js` içindeki önbellek sürümü `V` artırılır.

## Kübaj / enkesit hesap kuralları (hakediş)
- İmalatlar birbirine karışmaz (mükerrer yok): aynı düşeyde üst üste gelen imalat önceliğe göre tek sahibe yazılır
  (öncelik: yol / parsel / düşük kot / yüksek kot / ortak). Bölen çizgi parsel siyahıdır (= yol proje çizgisi).
- Varsayılan pay kuralı "Bölen çizgi: parsel siyahı (hakediş)" (`ecDividerSections`): tek zemin (yol siyahı, yoksa parsel siyahı),
  tek proje (yol kırmızısı, yoksa parsel kırmızısı); parsel siyahının zeminde kaldığı yer parsel, şevde çizginin parsel tarafı parsel,
  şev ayağından sonrası yol. 3 yüzeyle: Yol = Siyah → Kırmızı, Parsel = Parsel siyahı → Kırmızı. Yol2/267-1 NCZ'de hakediş
  (Python) sonucuyla parselde %0,5 içinde tutar; yol dolgusundaki fark çizilmemiş yol kırmızısı (6 kesit) kaynaklı.
- Yol ve parsel sınırı (kapalı alan) seçiliyse `ecDividerSections` alan kuralı: yalnız yol alanı → yol, yalnız parsel alanı → parsel,
  örtüşmede düşeyde parsel siyahı böler (zemin→parsel siyahı yol, üstü parsel; sıyırma yola). Zemin her yerde yol siyahı (ham).
- DOĞRULAMA (Yol 2 / 267-1 gerçek yüzeyler, /tmp/y2r, vol.py ızgara 0,2 m): yüzey Yol K 1.890 D 6.112 S 776 · GB K 285 D 12.473 S 1.351.
  A-CAD 5 m + kurpta 1 m + kurp düzeltmesi + bölen çizgi + iki alan: Yol K 1.864 D 6.105 S 773 · GB K 292 D 12.462 S 1.352.
  Kurp düzeltmesiz D 4.324 / 8.366 (kurp etkisi ~5.900 m³). Test: /tmp/acs/t_y2real.py 5
- Yol 1 doğrulaması (/tmp/y1r): yüzey kazı 86.046 m³; A-CAD (YOL_1_GZG ekseni, YOL_1_KUBAJ_ALANI iki parça, kırmızı
  "Tüm üçgenler") 85.923 m³. Kırmızı dosyası 3 üçgen tabakasından oluşuyor; tek tabaka seçilince 75.099 çıkıyordu.
  Aynı dosyadaki üçgen tabakaları `surfs()` içinde "Tüm üçgenler · dosya" olarak birleşik yüzey sunulur.
  Sınır alanı = tabakanın bütün kapalı alanları (`ecSameLayerPolys`); kesit genişliği eksene bağlı bloktan (`ecCentralSpan`),
  komşularından çok uzun kesit (kol/kurp) kısaltılır.
- Dolgu sıyırma tabanından hesaplanır. Sıyırma seçenektir: yok / sabit 20-25-30 cm / çizilmiş; tamamında / yalnız kazı / yalnız dolgu.
- Çizilmemiş çizgi kabul edilmez; ilk ölçüm esas alınır. Tarih biçimi gg.aa.yyyy.
- Ara hacim: ortalama alan yöntemi, alanlar 2 haneye yuvarlanır (hakediş Excel'i).
- Kurp düzeltmesi (Pappus, `ecCurveFactor`, varsayılan açık): her alan ağırlık merkezi ofsetindeki işaretli gerçek boyla
  çarpılır (iç tarafta kesitler kesişirse çift taranan pay düşer; çarpan sınırlanmaz). Düz eksende çarpan 1. Excel'de formül
  `ROUND((D+D)/2*C,2)±düzeltme`. Plan konumu olmayan (NCZ çiziminden okunan) kesitlerde düzeltme yapılamaz.
- Kurpta sıklaştırma (`ecCurveStep`, varsayılan 1 m): eksenin 0,5°'den fazla döndüğü her köşede W·tan(δ/2)+aralık boyunca
  sık kesit. 251/9 TIN testi (kırık eksen): 5 m+sıklaştırma kurp 3.232,6 · 1 m 3.240,2 · 0,25 m 3.236,5; düz 3.225.
  Birim testleri: /tmp/acs/curve_unit.js (yay) ve corner_unit.js (köşe) — gerçek hacmi verir.

- CAD ekranında da aynı hesap: `surfs(true)` (enkesit) dosyada kapalı gelen üçgen tabakalarını da alır; `window.ACAD_LAYFILE`
  yüz tabakası → kaynak dosya; aynı dosyanın üçgen tabakaları "Tüm üçgenler · dosya". Yol 2 CAD testi plandakiyle aynı (t_cady2.py).
- Yol 9 / 251-9 (/tmp/y9r): yüzey Yol K 3.954 D 2.040 S 491 · 251/9 K 17.651 D 2.833 S 629; A-CAD 1 m Yol 3.966/2.110/503,
  251/9 17.644/2.828/627. NetCAD 5 m sıyırma Yol 491, 251/9 742 (mükerrerli).
- Modüllerde CAD: sağ alttaki "✏️ CAD araçları" düğmesi `#v-cad` bölümünü modülün üstünde taşınır/boyutlanır pencere yapar
  (`<script id="acadCadFloat">`, `window.ACAD_CAD_FLOAT`); sekme değişince açık kalır, CAD sekmesine geçince normale döner.
- Plan ↔ CAD: plandaki "✏️ CAD'de düzenle" (veya CAD penceresinde "📥 Planı CAD'e al") planı ayrı CAD sayfasına ("PLAN · …",
  `sheet.planLink`) yükler: plan tabakaları aynı adla (aynı ad iki dosyada varsa "ad · dosya"), KUBAJ_EKSENI, KUBAJ_ALANI / PLAN_ALANLARI,
  PLAN_YAZI, PLAN_SIYAH_MODEL / PLAN_KIRMIZI_MODEL (üçgenler FACES). "📤 Plana gönder" `ACAD_PLAN_CAD.importPlan` ile geri yazar
  (önce `psnap`, planda Geri al çalışır); üçgen imzası değişmeyen model aynen kalır. Değişmeden gidiş-dönüş birebir aynı (t_plancad.py).
  `psnap` tipli dizileri (Int32Array tri) düz diziye çevirir; önceden Geri al ek dosya üçgen modellerini bozuyordu.
- Kamulaştırma (KGM · CAD ve paftalar kipi, "Yol ekseni + genişlik"): güzergâh tasarımı `k.pi` = [Y,X,R,ad] (haritada köşe /
  TXT "Ad Y X [R]" / tablo), `A.piAlign` ile eksen, kurp tablosu Δ(grad) T L TD–TF; km'ye göre genişlik `k.wtab` → `A.seritVar`
  (satır km'lerine köşe eklenir, doğrusal geçiş). `kmStripPts` hem Şerit oluştur hem kmCalculateRaw'da; canlı yenileme `kmLiveSoon`
  yalnız şerit sınırını (axisWidths) günceller, elle seçilen sınıra dokunmaz. KGM KAP/KML/KTB, plan ve evrak üretimi değişmedi
  (KTB tasarımdan `A.ktbYaz` ile). Test: /tmp/acs/t_kam1.py, t_kam2.py (Gerede NCZ, /tmp/kamt).
- Enkesit "⟂ Araziye bağla" (`ecTieGround`/`ecTieProfile`, 02.12.2026 kullanıcı krokisine göre): proje imalatın gövdesinden
  (yolda eksen, parselde kendi genişliğinin ortası) dışa izlenir; araziyle İLK ŞEVLE BULUŞTUĞU yerde (yaklaşan proje eğimi ≥ 1/4;
  platform geçişleri kesilmez) kesilir, kuyruk uzunluğu ne olursa olsun atılır. Komşu imalat seçiliyse (yolda parsel kırmızısı,
  parselde yol kırmızısı) kuyruk yalnız komşunun bulunduğu yerde atılır: komşu kuyruğun ucunu kapsıyorsa kesişimde, içeriden başlıyorsa
  komşunun başladığı yerde; komşu çizilmemişse (ör. yol kırmızısı çizilmemiş kesitlerde parsel kırmızısı yolun dolgusunu taşır) kesilmez.
  Şev buluşması yoksa eski kural (en dıştaki kesişimden sonra ≤3 noktalı açılan sarkan uç). Kesişim yoksa ve uç zeminde değilse dolgu
  (vars. 1,5/1) / yarma (1/1) şeviyle araziye uzatılır. Kapsam: bu kesit / tüm kesitler; proje: etkin / "Yol + parsel kırmızısı"
  (önce parsel, sonra yol; yol kırmızısı yol siyahına, parsel kırmızısı parsel siyahına bağlanır), tek Geri al.
  Gerçek test (Yol 2 / 267-1 NetCAD NCZ, roller YOL_2_SYH / YOL_2_KRM / 267_1__1_ (parsel siyah) / 267_1_PAR (parsel kırmızı)):
  tümüne uygulanınca hacim farkı < 0,5 m³, boşluk / örtüşme yok; Yol 9 / 251-9'da parsel kazısı −79 m³ (sarkan uçlar).
  Test: /tmp/tie/unit.js (A–G kroki durumları), t_real.py, t_areas.py; `ACAD_ENKESIT._t()` test kancası (EC ve fonksiyonlar).
- Telefon: plandan seçim yaparken enkesit paneli `ec-picking` ile alta iner (yalnız durum + seçim çubuğu); CAD penceresi
  760 px altı / dokunmatikte tam ekran. Test: /tmp/acs/t_mob.py (390×844).
- GROBETON (kullanıcı kuralı, 01.12.2026): bina temel dolgularında (temel çevre + temel içi) grobeton MİNHA EDİLİR; kazıdan düşülmez.
  Temel Kazısı ve Dolgusu modülü (`kd-script-app.js`, `gb()`/`gbAuto()`): kalınlık `gbT` (vars. 0,10) ve taşma `gbO` (vars. 0,10).
  Çevre = dolgu yapılan her kenar için kenar × taşma + taşma² (rezerv / dolgusuz kenar 0); temel içi = her tam dolgu boşluğu
  a×b − (a−2·taşma)(b−2·taşma) (halka verisinde çevre×taşma − 4·taşma²). Minha = ROUND((çevre + iç alan) × kalınlık, 2);
  Net dolgu = ROUND(brüt − minha, 2). Kartta alanlar elle düzeltilebilir (boş = otomatik). 261/1: B315-B316 5,72 + 13,98 → 1,97,
  net 301,60; B319 3,61 + 6,992 → 1,06, net 161,44; toplam net 463,04 (onaylı Excel ile aynı). Simülasyon ve özetler net dolguyu yazar.
  Çıktılar: Python üretici (`kd-asset-generator.txt`, build.py `grobeton()`): planda GROBETON_ALANI / GROBETON_DOLGUSUZ şeritleri,
  1-1 ve 2-2 kesitte temel altı bandı, tabloda grobeton satırları + Net Dolgu; Excel'de "C) GROBETON MİNHASI" + NET DOLGU,
  ÖZET'te Brüt | Grobeton minhası | Net. Gerçek proje çıktısı (`parcel-output`) aynı satırları ve kesitte GROBETON bandını yazar.
  Örnek paket (`kd-asset-kesitler.zip`, `hakedis.xlsx`, data-key) yeni üreticiyle yenilendi. Test: /tmp/gb/t_kd.py, t_dl.py, t_po.py.
- Kazı planı (KAZIPLAN, `kaziUret(e,o,opt)`): "↕ Taban kotu · canlı" kaydırıcısı (Opus'taki Kübaj ve Kazı / Hacim paneli örnek alındı, veri alınmaz).
  Kaydırırken `opt.live` (30.000 hücreli hızlı ızgara, persist/outShow/3B yok, rAF ile kısılır), bırakınca kesin hesap (400.000 hücre);
  kaydırma oturumu tek `snap0` (tek Geri al). Çıktı: Kazı, Dolgu, Net = dolgu − kazı (eksi: malzeme artar), Ort. Δ = Net / alan, sıfır hattı içi alan.
  Alan yoksa panelden çizilir: «▭ Alan çiz ve üret» (kapalı) / «╱ Hat çiz» (duvar, kanal, boru; açık hat, çalışma payı sağa ve sola,
  uçlar yuvarlak) — KAZI_SINIR tabakası, Enter/sağ tık bitirir, G geri; taban kotu boşsa çizilen yerin arazi ortalaması.
  "⚖ Dengeli kot": kaydırıcı aralığında ikiye bölme (net = 0). `KZ_SONRA` kesin üretimden sonra aralığı araziden kurar (sıfır hattı kutusu ± 3 m).
- Kazı planı çıktısı (panelde tek satır «📤 Çıktı», kullanıcı: "aşırı düğme istemiyorum, GNSS vb. not düşmeyelim"): 📄 PDF (`pvOpen`),
  📐 DWG, 🧊 Yüzey DXF (`gnssDxf`: sade R12, yalnız KAZI_YUZEY 3DFACE + kotlu kazı çizgileri), • Nokta NCN (kazı köşeleri TB/SU/SA/SF + NKOT,
  "Ad Y X Z", BOM yok). Kullanıcının saha cihazı STEC SDI: yüzey DXF, altlık DWG, nokta TXT/NCN açıyor. Farklı kaydet'te «DXF · yalın yüzey»
  (açık tabakalar). İLERDE yol projesi yüzeyleri de aynı `gnssDxf` ile istenecek. Arayüze yeni düğme / açıklama eklerken sade tut.
- Kübaj hesabı · 02 «Sabit kot / Kazı planı» (11.12.2026, kullanıcı: "kazı planını kübaj hesabının içine koy"): kartın altında
  «⛏ Kazı planını aç» (`<script id="acad-kubaj-kazi-plani">`): plan CAD sayfasına alınır (`ACAD_CAD_FLOAT.planIn`, siyah = PLAN_SIYAH_MODEL,
  kırmızı PRJ ile hariç), `CADX.kaziPanel(host)` CAD'deki KAZIPLAN panelini (#kazBox, `KZHOST`) buraya taşır; tek hesap kodu.
  Çiz / seç / 3B / PDF tıklanınca CAD penceresi açılır; telefonda panel görünsün diye pencere kapatılır. CAD'den KAZIPLAN açılınca panel geri döner.
- Kübaj sadeleştirme (`<style id="acadKubSade">`): Akıllı proje kontrolü yalnız Veri + Plan; enkesit antet/imza editörleri
  (kubKesitAntet, kubCiktiAntet) gizli — aynı alanlar Raporlar'daki "Antet ve imza bilgileri"nde. Öğeler silinmedi, CSS ile gizli.
  Veri sayfasında «Güzergah başlangıcı» (km0 → Kesit ayarları sKm0 / Enkesit) ve «Proje dosyası» (kaydet = üstteki Proje kaydet → #saveJ,
  aç = Plan «Cihazdan proje aç») kartları gizli (12.12 isteği, ekran görüntüsü).
- Kübaj hesabı yöntem sekmeleri (`<style id="acadKubYontem">`, `window.kubYontem(n)`, localStorage "acad-kub-yontem"; kullanıcı:
  "üstten seçince açılsın, altta tekrar var, karmaşa"): 01 → sdCard (+ Rapor bilgileri), 02 → bazCard (+ Rapor bilgileri, Kazı planı),
  03 → kAyar + Enkesit yöntemi / Kesit önizleme / Kesit listesi. Diğerleri gizli. returnToBoundaryCard ve «Kübaj hesabına git» doğru sekmeyi açar.
- Geri dolgu (kazı planı panelinde «⤓ Geri dolgu», 11.12.2026; `geriDolgu(opt)`, `gdCiz(r)`, ayarlar GDP / localStorage "acad-geridolgu"):
  yalnız kazılan hücrelerde (arazi > kazı yüzeyi) dolgu = hedef üst − max(kazı yüzeyi, yapı üstü). Hedef: doğal arazi (− «araziden aşağı» payı)
  ya da sabit kot (canlı kaydırıcı). Yapı: kazı alanının kendisi (KZSON.src, çalışma payı içi; hatta «hat genişliği» şeridi) / çizimden seçilen
  kapalı alanlar / yok; yapı üst kotu boşsa yapı dolgu üstüne kadar. Çıktı: sıkışık hacim, yapı hacmi, alan, ort. yükseklik, arazi üstüne taşan,
  gevşek ihtiyaç (kabarma), kazıdan çıkan → artan / eksik, katman tablosu (katman kalınlığı). Çizim: GERI_DOLGU (sabit kotta üst sınır, kapalı
  pline), GERI_DOLGU_YUZEY (kazı yüzeyi z=kot düzlemiyle kesilip düzlenir), GERI_DOLGU_YAZI. Kazı yeniden üretilince `GD_SONRA` yeniler.
  Birim testi /tmp/gd/test.js (10×10 taban, 1/1 şev, 3 m: 516 / yapılı 324+192 / yapı üstü 98: 452 / kot 99: 162,7 — analitikle birebir).
  Temel + bina (12.12 kullanıcı krokisi: temel minha, dolgu temelin taşan kısmından binaya dönüp bina yüzünden yükselir): «Temel üst kotu»
  + «Bina temelden içeride (m)» (GDP.tas) → yapı katları: temel poligonu temel üstüne kadar, `offsetPts` ile içe çekilmiş bina poligonu
  sonsuza kadar; hücrede en yüksek kat üstü alt sınır. Test: temel 8×8 üst 98, içeride 1 → 380 (minha 136); kot 99 → 190,67.
  Basamaklı kazı (krokide +2/+4/+6) kazı planındaki palye ayarıyla yapılır.
  12.12 genelleme (kullanıcı: "bina, istinat, dere imalatı temeli… her şey olur; önemli olan arazinin mevcut durumuna göre geri doldurmak;
  tanıtım için kazdık → bu hale geliyor → doldurunca bu hale geliyor, kesitli isteyebilirler"): `gdKatlar(S)` temel + gövde
  («Gövde temelden içeride», «Gövde üst kotu» GDP.gust — boşsa üste kadar, doluysa üstü de doldurulur, ör. menfez); açık hatta da çalışır.
  «📐 Aşama kesiti» (`gdKesit(a,b)`): iki nokta → planın sağında 1/1 ölçekte üç panel: 1 MEVCUT DURUM, 2 KAZI VE YAPI, 3 GERİ DOLGU SONRASI;
  GD_KESIT* tabakaları (arazi kahve, kazı kırmızı tarama, yapı gri, dolgu mavi tarama), planda K1–K1' izi, alanlar (kazı = yapı + geri dolgu).
  Test /tmp/gd/test_kesit.js: orta kesit kazı 39 = yapı 20 + dolgu 19; gövde üstü 99 → 14 + 25; gövde üstü 99 hacim 416.
  12.12 gözden geçirme: panel notları kısaltıldı (açıklamalar düğme başlıklarında), katman / kabarma «Katman kalınlığı ve kabarma» altında;
  geri dolgu bir kez hesaplandıysa ayar değişince 0,45 sn sonra kendiliğinden yenilenir; aşama kesitleri izde uçlarını saklar
  (gkA/gkB/gkNo) ve `gdKesitYenile()` ile her geri dolgu / kazı yenilenmesinde aynı yerde güncellenir.
- Nokta ağı (CAD → Arazi grubu «⁙ Nokta ağı», NA / NAG; `CMDS.NOKTAAGI`, tracer.3d «Nokta Oluştur» örnek alındı): kapalı alan içinde
  kare ya da şaşırtmalı ızgara, aralık, içe sınır ofseti, isteğe bağlı sınır boyunca nokta; kot aktif arazi modelinden (kotModel) ya da
  kazı planı yüzeyinden (KAZI_YUZEY). Hariç: yol (YOL/ASFALT/KALDIRIM… kapalı alanları), bina (BİNA/YAPI/BLOK…), şev ([SŞ]EV… alanları
  + kazı planı şev bandı KAZI_SIFIR − KAZI_TABAN). Noktalar ve kot yazısı NKOT tabakasında (yazı = mm × ölçek/1000), `naId` = alan id;
  aynı alanda yeniden üretince eskisi silinir. Ölçülmüş nokta değildir; KOTYAZ NKOT'u zaten almaz. GRID kısayolu KARELAJ'a ait, kullanılmadı.
- 12.12 kolaylıklar (kullanıcı tracer.3d «Devam Et» / «Nokta Oluştur» gösterdi, "işimizi kolaylaştıracak yeniliklere açığım"):
  imleç satırı (#cadXY, `cadImlecKot`) arazi modeli varsa dokunmadan Z + eğim % (1/n) + iniş yönü oku; «↪ Devam et» (DV, `CMDS.DEVAMET`):
  açık çizgiyi seç, yakın uçtan devam (kotlu çizgide yeni köşe kotu yakalanan nokta / kotAt), tek Geri al; Şev çiz (HZ_SEV) ve Şev tarama
  (HZ_SEVTARA) Arazi grubuna da kondu: `hzZ` ARZ yoksa çizim arazisinden (kotModel) kot alır, ölçülmüş nokta yoksa şev çizgileri
  `drape(e,2)` ile araziyi izler; iki çizgi önceden seçiliyse Şev tarama hemen tarar.
- Şevi araziye bağla (SB, `CMDS.SEVBAGLA`, `sevBagla`): kullanıcı "halihazır / çizim için bu şev olmaz, kazı planında zaten araziye bağlanıyor"
  dedi → menü düğmesi kaldırıldı, komut yalnız SB yazınca çalışır (birim testi /tmp/gd/tsev.js). PRJ artık SEV_YUZEY ve GERI_DOLGU'yu
  arazi modelinden hariç tutar.
- Kazı planı derinlik renkleri (`kzRenkYap` / `kzRenkCiz`, `var KZRENK`): kaziUret ızgarasından (canlıda da) raster; kazı kırmızı, dolgu mavi,
  koyuluk √(derinlik / en derin); KAZI_RENK tabakası (aç/kapa), panelde «🎨 Derinlik renkleri» + lejant (en derin kazı / en yüksek dolgu).
  drawFaces içinde çizilir (FC anahtarına KZRENK.v eklendi). Kalıcı değil (sayfa yenilenince kazı planı yeniden üretilince gelir).
- Arayüz yazısı: `<style id="acadTypography">` (Segoe UI Variable / Inter yığını, bir tık büyük).

## Hakediş teslim formatı (4. hakediş, 04.12.2026, "163-Toprak İşleri" — esas şablon)
- Bina adı (5. hakedişten itibaren; 4. hakediş "B 304" yazılarıyla basılıp imzalanarak teslim edildi, olduğu gibi kalır — idare düzeltme isterse 4. hakediş de aynı kurala göre düzeltilir): B319 / B304 DENMEZ, "B" yazılmaz. Blok numarasıyla yazılır: KT1-304, KT2-307/308, KT2-311/312, KT2-315/316, KT2-317/318, KT2-319
  (sayfa adında "/" yerine "-": KT2-307-308). Özet satırı: "261/1 ( KT1-KT2  BLOK ) 315-316 TEMEL KAZISI".
- Çıktı dosyaları (NCZ, PDF, DWG, DXF) üretilirken ya da düzeltilirken orijinalin yazı karakterleri (Türkçe harfler dahil), yazı fontu / stili,
  yazı yüksekliği, renkleri, tabakaları ve çizgi tipleri BOZULMADAN korunur; yalnız istenen değer değişir. Teslimden önce orijinalle yan yana kontrol edilir.
- Klasör: 163-Toprak İşleri / 164-Yol Toprak İşleri / YOL-1, YOL-2+267-1, YOL-8+261-1, YOL-9+251-9 (her birinde ENKESITLER .NCZ + .dxf + .pdf);
  165-Bina Toprak İşleri / 162-Bina Kazı İşleri (her bina Kazi_Kesiti .DWG + .pdf), 163-Bina Dolgu İşleri (Dolgu_Kesiti .DWG + .NCZ + .pdf,
  267_1_ENKESITLER), 164-Bina Toprak İşleri İcmali.xlsx; kökte 166-Toprak İşleri İcmali 4.Hakediş.xlsx. Dosya adı sonunda tarih (_04.12.2026 / _04-12-2026).
- Enkesit PDF: A3 yatay, sayfa başı "ENKESİT" antedi (İŞİN ADI, İŞVEREN, MÜTEAHHİT, HAKEDİŞ TARİHİ, HAKEDİŞ NO 04, YOL NO 02, POZ NO 2200/Ö - KGM2206),
  1/150 kesit, satırlar: YOL n PROJE KOTU / KIRMIZI KOT / SIYIRMA / SİYAH KOT, altta "(1) 0 + 342.68", imza bloğu (Müteahhit Erhan CERİT,
  Harita Müh. Kerim KUYUCAKLIOĞLU, Kontrol Müh. Ferdi KARGILI; ADI SOYADI / TARİH / İMZA). Kazı/dolgu kesiti PDF: A4 dikey, "KAZI KESİTİ" antedi,
  sağda KÜBAJ HESABI (Ortalama Alan Yöntemi) tablosu, altta imza bloğu.
- 166 icmal sayfaları: 01-YOL1-Kazı-Dolgu, 02-YOL1_Sıyırma Kazısı, 03/04 YOL1 İyileştirme kazı/dolgu, 05/06 YOL2, 07/08 YOL8, 09/10 YOL9,
  11-261-1-KT1-KT2 BLOK, 11A…11G bina sayfaları (11A özet gizli), 12/13 251-9 KP BLOK, 14/15 267-1 GB BLOK, 16-YOL KBJ ÖZETİ, 17-BİNA KBJ ÖZETİ (yatay).
- Kübaj cetveli ("YOL İŞLERİ / BİNA İŞLERİ KÜBAJ CETVELİ"): antet B3–B10 (YOL NO ya da PARSEL/BLOK NO, POZ NO / AÇKL, KM: başlangıç–bitiş ARASI),
  I8 GENEL TOPLAM, I9 = kazı toplamı, I10 = dolgu toplamı; sütunlar Kilometre | Ara Uzaklık | ALAN YARMA/DOLGU | HACİM YARMA/DOLGU | KÜMÜLATİF.
  KM satırı ile ara satırı dönüşümlü (ara uzaklık ve hacim iki KM'nin arasındaki satırda). Tarih/hakediş no diğer sayfalarda '01-YOL1-Kazı-Dolgu'!C6/C7'ye bağlı.
  Ara hacim formülü (yarma/dolgu geçişinde piramit): =IF(AND(D1>0,D2=0,E2>0),ROUND(L/2*D1^2/(D1+E2),2),IF(AND(D2>0,D1=0,E1>0),ROUND(L/2*D2^2/(D2+E1),2),ROUND((D1+D2)/2*L,2)))
  (dolgu için D↔E). Sıyırma sayfalarında düz ROUND((D1+D2)/2*L,2). Kümülatif =önceki+ara.
- Pozlar: 2200/Ö yarma kazısı, 2500/Ö reglaj, KGM/2206 dolgu sulama-sıkıştırma, KGM/15.005 zayıf zemin (iyileştirme), PAÇAL K temel kazısı, DOLGU 1.
  Özetlerde Bu Hakediş = Toplam − Önceki Hakediş; yol kazısı toplamı = Kazı-Dolgu I9 + Sıyırma I9.
- 164 Bina icmali: ÖZET (1) KAZI – PAÇAL K, 2) DOLGU 1: Brüt | Grobeton minhası | Net) + her bina sayfası (KÜBAJ HESABI tablosu, dolgulu binalarda
  TEMEL İÇİ VE TEMEL ÇEVRE DOLGUSU, BRÜT, Grobeton minhası, NET DOLGU), A4 dikey, imza bloğu.

## Bina temel kazısı / dolgusu R1 (kontrol mühendisi revizyonu, 09.12.2026) — BUNDAN SONRA ESAS FORMAT
- Esas dosyalar ve kurallar: `ornekler/261-1_Bina_R1_04.12.2026/` (HESAP.md, kazı/dolgu NCZ+PDF, 164 ve 166 R1 Excel, şekiller).
- Kazı: temel köşesinden 0,60 pay + 1/1 şev; Kübaj = h × (Üst + Alt) ÷ 2; h NetCAD hacminden geri hesap.
  Komşu önce kazıldıysa komşunun ödenen sınırı (0,60 + 1/1) yeni kazıyı bitirir → ters şev (mükerrer/eksik yok);
  komşu yüksekse komşu temel yüzünde dik + basamak. Krokide taban kotları yazılır. Toplam 1.980,30 m³.
- Dolgu: kazı alanı = R1 üst alanı; çevre dikdörtgen şeritler (genişlik 0,60 + h); kesit yamuk (0,60 + 0,60+H)/2 × H;
  ortalama yükseklik = hacim ÷ şerit alanı; hedef kot komşuya göre (komşu tabanı / komşu temel altı / subasman −0,20 / yok).
  Net dolgu 292,109 + 141,700 = 433,809 m³.
- Adlandırma: "BLOK NO : KT2-319"; "B"/"BİNA" yazılmaz.
- Kod (Temel Kazısı ve Dolgusu, `kd-script-app.js`): `KC.r1Off/r1Dims/r1Kazi` (komşu önce kazıldıysa alçak komşu:
  alt = boşluk − 0,60 − kot farkı, üst = alt − h; yüksek komşu: alt = boşluk (dik), üst = boşluk − 0,60 − (h − kot farkı);
  h ve ölçüler V = h·(Ü+A)/2 ile birlikte çözülür), `KC.r1Dolgu` (şerit kesiti yamuk + köşe kapalı formül; köşe ±v (arka-ön)
  tarafına, ±u tarafı dolgusuzsa ona, rezerv tarafında 0,60 bandı ±v'de). Arayüzde `r1Context` (dört yandaki komşu, boşluk,
  temel alt kotu, kazı sırası) ve `r1Fill`. 261/1 ile birim testi (/tmp/kd/t_r1.js): 319, 315/316, 317/318 kazı R1 ile birebir;
  315/316 dolgu birebir, 319 dolgu ±2 dm³; KT1-304 simetrik h ile 13,70/14,56 (kullanıcı ölçüsü 13,66/14,49).
- Sıradaki bina (ör. KT2-309/310) istendiğinde: HESAP.md "Sıradaki bina hesabı" adımları; araçlar `ornekler/261-1_Bina_R1_04.12.2026/araclar/`
  (`tin_kazi.py "AD" u0 u1 v0 v1 taban` mükerrersiz TIN hacmi, `r1_hesap.js bina.json` R1 ölçüleri). 309/310 ön hesap 362,72 m³.

## NetCAD dosyaları
- Kesit dosyası **KSE** (UTF-8, CRLF): `2 @…` ayar, ` 1 sıra KM MODEL|PS` kesit başı, ` 0 ofset kot [SOL|SAĞ|SRn]` nokta.
  Aynı KM tekrar yazılırsa ayrı parça (arası ölçüsüz). Ofset eksenden gerçek mesafe (sol −, sağ +). `._KSE` = NetCAD yedeği.
- Güzergâh **KTB** (`A.ktbParse` / `A.ktbAxis`, başlangıç KM `km0`).
- NCZ enkesit çiziminde ofset 0 = `INFO_CER` tabakasındaki kısa düşey çizgi; ölçek "1/N" yazısından, kot "Kıyas =" çizgisinden.
- Renk: `layerRGB` öncelikli, yoksa ACI (`K.aciHex`). Beyaz tabaka açık zeminde koyu çizilir.

## Kod haritası (index.html tek dosya)
- Enkesit paneli `<script data-src="cad.js">` IIFE içinde, `ec*` fonksiyonları; `window.ACAD_ENKESIT` (open, openFromPlan…).
  Okuma: NCZ/DXF (`ecNetcadDocument`), KSE (`ecKseDocument`), JSON, CSV. Yazma: PDF/DXF pafta, CSV, Hakediş Excel (`ecExportXlsx`),
  NetCAD KSE (`ecExportKse`, bayt bayt geri yazar).
- Kübaj plan sayfası: `window.ACAD_KUB_PLAN` köprüsü; plandaki "Enkesit" düğmesi aynı enkesit panelini açar, kesitler planda canlı çizilir.
- Test düzeni: `/tmp/acs/acadtest.py` (giriş için localStorage `acad_ses` init script), ENKESIT komutu ile panel açılır.

## Yol / parsel KSE ayrımı iş akışı (kullanıcı kuralı, 10.12.2026) — BUNDAN SONRAKİ İŞLERDE ESAS
- ANA MANTIK (kullanıcı, 10.12.2026; "yap" / "yardım et" dendiğinde hep bununla): bu projede ÖNCE YOL, SONRA PARSEL.
  Parsel siyahı, yolun BİTMİŞ projesine (yol proje kotu + şevi) bağlanır; bölme, bu çizginin araziyi kestiği yerden yapılır.
  Yol: arazi → yol kırmızısı, bitmiş proje çizgisinin yol tarafında; parsel: parsel siyahı (= bitmiş yol projesi / arazi) → parsel kırmızısı.
  Aynı eksende (Yol 9 / 251-9) yol proje kotu ayrıca gösterilmez, parsel siyahının şev kısmıdır. Elle yapılmış eski kesitlerde
  kaçak olabilir (ör. yol kırmızısı şevi izlemeyip dik kesilmiş): kesit kesit mükerrer / ödenmemiş alan raporu verilir.
- SIYIRMA MÜKERRERİ (kullanıcı, 10.12.2026): düşeyde yol ve parsel sıyırması üst üste gelirse sıyırma bir kez sayılır.
  Mükerrer olacak yerde (sonra yapılan imalatın, yani parselin) sıyırma çizgisi siyaha çıkar ve siyahı takip eder; orada sıyırma 0,
  sıyırma ile kırmızı arası doğrudan dolguyu verir. Sıyırma önce yapılan imalatta (yol) kalır.
- ARAÇ: `ornekler/kse_ayirma/kse_ayir.py` (BENIOKU.md). Aynı eksen: yol kırmızısı bantta clamp(parsel siyahı, yol siyahı, yol kırmızısı),
  parsel sıyırması yol sıyırmasının olduğu yerde parsel siyahı. Farklı eksen: parsel ekseninde ŞEV DİBİ (parsel siyahının araziden
  ayrıldığı nokta; --zemin ile otomatik ya da --sevdibi "KM;ofset" elle) — şev dibinden yol tarafında parsel sıyırması parsel siyahını izler.
  Nokta silinmez, değişmeyen satır bayt bayt aynı. Yol 9 testi: yol kazı 4.888 → 3.913 (yüzey 3.954).
  NOT: elimizdeki HKDS_4 Yol 9 / 251-9 KSE'leri (30.11.2026) kullanıcının ~01.12'de elle düzeltmesinden ÖNCEKİ hal (yol kırmızısı
  şev bandında parsel kırmızısıyla aynı çizgi). Teslim edilen PDF düzeltilmiş halden; son KSE'ler bize gelmedi.
- KSE dosyaları AYRI AYRI gelir (her yüzey kendi dosyası: yol siyah, yol kırmızı, parsel siyah, parsel kırmızı …); kesitler aynı
  KM'lerde birleştirilerek değerlendirilir. 1 KSE = 1 proje (yüzey), bütün KM'ler aynı dosyada; tüm KSE'lerde başlangıç ve
  bitiş KM'si (kesit KM'leri) aynıdır. A-CAD'de "Proje / KSE / NCZ aç" ile hepsi birlikte açılır (KTB ile). Claude imalatları ayırır: parsel imalatı parselde, yol imalatı yolda
  (bölen çizgi = şevdeki parsel siyahı / yol proje çizgisi, mükerrer ve eksik yok; kural yukarıdaki `ecDividerSections`).
- Dosya BOZULMAZ: ayar satırları, kodlama (UTF-8), CRLF, kesit başı düzeni, sıra/KM, MODEL|PS adları, SOL/SAĞ/SRn etiketleri aynen kalır;
  yalnız ayrım için gereken noktalar değişir/eklenir; her dosya kendi adıyla ayrı geri verilir. Geri verilen KSE NetCAD'de açılmalı; teslimden önce orijinalle satır satır karşılaştırılır.
- Hesap iki yoldan: Claude hacmi hesaplar (ortalama alan, alanlar 2 hane, hakediş Excel'i formatında), kullanıcı NetCAD ile teyit eder;
  fark kesit kesit raporlanır.
- Parsel kendi ekseninde olabilir (ör. 267/1 GB Blok, Yol 2 ile aynı eksende değil; ayrı KTB, ayrı KM'ler, ayrı enkesit seti).
  O zaman da bölen aynı şevdir: Yol projesinden gelen proje kotu (yol kırmızısı + şevi) parselin SİYAHI olur. Yol: siyah → yol proje;
  parsel: yol proje (= parsel siyah) → parsel kırmızı. Yol 2 A3 paftasındaki mavi "YOL 2 PROJE KOTU" bu çizgidir.
  Yol henüz proje kotuna ulaşmadıysa (yol kırmızısı = bugünkü durum, proje kotunun altında) pafta üç çizgiyi gösterir:
  SİYAH, KIRMIZI (bugünkü) ve YOL n PROJE KOTU (nihai). Bölen her zaman NİHAİ yol proje kotudur (araziyi o böler), bugünkü kırmızı değil:
  yol imalatı = siyah → bugünkü kırmızı, yalnız yol proje çizgisinin yol tarafında; proje kotuna kadar kalan kısım sonraki hakedişe kalır.
  Kullanıcı NetCAD'de bunu elle yapıyor: kazı da dolgu da olsa kırmızıyı, şeve saplandığı noktadan sonra şevin (yol proje çizgisinin)
  üstünden çiziyor ki imalat öbür tarafa taşmasın. Araç bunu otomatik yapacak: kırmızı, bölen şevle kesiştiği yerden sonra şevi izler,
  alan bölen çizgide kapanır (kazıda ve dolguda aynı).
  Farklı eksenli işte ayrım KM eşleşmesiyle değil plan koordinatıyla yapılır: iki güzergâhın KTB'si gerekir.
- Görsel referans: Yol 9 / 251-9 enkesit PDF'i (antette ADA PARSEL; SİYAH/KIRMIZI/SIYIRMA (PARSEL) satırları parsel genişliğinde,
  (YOL n) satırları yol genişliğinde). Yazım: "SIYIRMA" ("SYIRMA" değil).

## Açık işler
- 5. HAKEDİŞTE: Yol 9 şev üstü üçgenleri (4. hakedişte kırmızı −21 civarında dik kesildi, KM 200–270 arası kesit başına 1–9 m²,
  ≈200–250 m³) bölen şev kuralıyla doğru hesaplanacak. 4. hakediş Yol 9 (166 R1): yarma 3.582,62 · dolgu 1.970,21 · sıyırma 480,87;
  imzalı PDF ölçümüyle doğrulandı (3.604 / 1.995 / 480, ±%1). Kullanıcının son KSE'leri istenecek.
- Planda NetCAD çizgi tipi desenleri (şimdilik tek tip kesikli).
- KSE'de SRn etiketleri yeniden üretilmiyor (SOL/SAĞ yazılır; kotlar aynı).
