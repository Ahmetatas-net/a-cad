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
- Dolgu sıyırma tabanından hesaplanır. Sıyırma seçenektir: yok / sabit 20-25-30 cm / çizilmiş; tamamında / yalnız kazı / yalnız dolgu.
- Çizilmemiş çizgi kabul edilmez; ilk ölçüm esas alınır. Tarih biçimi gg.aa.yyyy.
- Ara hacim: ortalama alan yöntemi, alanlar 2 haneye yuvarlanır (hakediş Excel'i).
- Kurp düzeltmesi (Pappus, `ecCurveFactor`, varsayılan açık): her alan ağırlık merkezi ofsetindeki işaretli gerçek boyla
  çarpılır (iç tarafta kesitler kesişirse çift taranan pay düşer; çarpan sınırlanmaz). Düz eksende çarpan 1. Excel'de formül
  `ROUND((D+D)/2*C,2)±düzeltme`. Plan konumu olmayan (NCZ çiziminden okunan) kesitlerde düzeltme yapılamaz.
- Kurpta sıklaştırma (`ecCurveStep`, varsayılan 1 m): eksenin 0,5°'den fazla döndüğü her köşede W·tan(δ/2)+aralık boyunca
  sık kesit. 251/9 TIN testi (kırık eksen): 5 m+sıklaştırma kurp 3.232,6 · 1 m 3.240,2 · 0,25 m 3.236,5; düz 3.225.
  Birim testleri: /tmp/acs/curve_unit.js (yay) ve corner_unit.js (köşe) — gerçek hacmi verir.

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

## Açık işler
- Planda NetCAD çizgi tipi desenleri (şimdilik tek tip kesikli).
- KSE'de SRn etiketleri yeniden üretilmiyor (SOL/SAĞ yazılır; kotlar aynı).
