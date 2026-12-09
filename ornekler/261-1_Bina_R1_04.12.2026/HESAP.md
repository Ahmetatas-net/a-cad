# 261/1 KT1-KT2 Blok — Bina Temel Kazısı ve Dolgusu, R1 (kontrol mühendisi revizyonu)

4. hakediş (04.12.2026) bina kazı/dolgu hesabının kontrol mühendisi isteğiyle yenilenmiş hali.
**Bundan sonra kazı ve dolgu bu formatta hesaplanır ve çizilir.** Esas dosyalar bu klasördedir
(NCZ + PDF kullanıcının NetCAD'de düzenlediği son hal; Excel'ler aynı değerlerle).

## Klasör
- `kazi/` — KT1-304, KT2-307-308, KT2-311-312, KT2-315-316, KT2-317-318, KT2-319 `_Kazi_Kesiti_R1_04-12-2026` (.NCZ + .pdf)
- `dolgu/` — KT2-315-316, KT2-319 `_Dolgu_Kesiti_R1_04-12-2026` (.NCZ + .pdf)
- `164-Bina Toprak İşleri İcmali R1.xlsx` — ÖZET + KT1-304, KT2-307-308, KT2-311-312, KT2-315-316, KT2-317-318, KT2-319
- `166-Toprak İşleri İcmali 4.Hakediş R1.xlsx` — 11A-261-1 KT1-KT2 KÜBAJ ÖZETİ (görünür), 11B–11G bina sayfaları, 17-BİNA KBJ ÖZETİ (önceki hakediş = R1)
- `sekiller/` — şev geri dolgusu açıklama şekilleri (kontrol mühendisine anlatım)

## Adlandırma
"B" ve "BİNA" yazılmaz. Antet: `261/1         BLOK NO :  KT2-319`. Bina adları KT1-304, KT2-307/308, KT2-311/312,
KT2-315/316, KT2-317/318, KT2-319 (dosya/sayfa adında "/" yerine "-").

## Kazı
- Temel köşesinden **0,60 m çalışma payı**, sonra **1/1 şev**.
  Şev altı = temel kenarı + 2 × 0,60; şev üstü = şev altı + 2 × h.
- **Kübaj = Yükseklik ortalaması × (Üst Alan + Alt Alan) ÷ 2** (ortalama alan yöntemi).
- Yükseklik ortalaması h: NetCAD'in arazi (siyah) modeli ile temel alt kotu arasındaki hacimden geri hesap,
  h = Hacim ÷ ((Üst + Alt) ÷ 2) = arazinin temel tabanından ortalama yüksekliği. Arazi modeli kontrolü ±8 cm içinde.
- Tablo yazımı: kenarlar ve h 3 basamak (`24,320 m`, `0,857 m`), alanlar 3 basamak, kübaj 2 basamağa yuvarlanıp 3 basamak yazılır (`325,530 m³`).
- **Komşu önce kazıldıysa** komşunun ödenen kazı sınırı (0,60 pay + 1/1 şev) yeni binanın kazısını o tarafta bitirir;
  mükerrer de eksik de olmaz. O tarafta şev **ters** görünür (şev üstü çizgisi şev altının içinde kalır; ilk teslim B317-B318'deki mantık).
  - Komşu daha **alçaksa** (ör. KT2-319 910,05 → KT1-304 910,55): komşunun şevi yeni tabana komşu temelinden 0,60 + kot farkı
    uzakta ulaşır = şev altı; şev üstü bundan h kadar içeride.
    KT1-304: şev altı 304 temel yüzünün 1,00 m içinde, şev üstü 1,258 m daha içeride.
  - Komşu daha **yüksekse** (KT2-315/316 911,25 → KT2-317/318 910,65): komşunun temeli altı kazılamaz, yeni taban komşu temel yüzünde
    dik biter (şev altı); basamak: 0,60 dik → komşu tabanında 0,60 yatay (komşunun payı) → komşunun 1/1 şevi; şev üstü komşu şevinin
    zemine çıktığı yer. Basamağın altındaki küçük üçgen (~2,90 m³) hesaba katılmaz (idare lehine kabul).
- Krokide taban kotları yazılır (ROL_CEPHE): `KT2-319 TABAN KOTU 910.05`, `KT1-304 TABAN KOTU 910.55` …
- Kırmızı çizgiler (KÜBAJ_ALANI, 3HAT-2BOŞ, kapalı çoklu çizgi): temel / şev altı / şev üstü. Plan ve 1-1 / 2-2 kesit uçları karşılıklı.

| Bina | Taban | Şev üstü uzun × kısa | Şev altı uzun × kısa | h | Kübaj m³ |
|---|---|---|---|---|---|
| KT1-304 | 910,55 | 13,66 × 14,49 | 13,70 × 12,05 | 1,258 | 228,34 |
| KT2-307/308 | 913,75 | 24,32 × 17,02 | 22,60 × 15,30 | 0,857 | 325,53 |
| KT2-311/312 | 912,45 | 24,74 × 17,44 | 22,60 × 15,30 | 1,070 | 415,83 |
| KT2-315/316 | 911,25 | 24,86 × 17,56 | 22,60 × 15,30 | 1,130 | 442,01 |
| KT2-317/318 | 910,65 | 18,55 × 17,15 | 20,40 × 15,30 | 0,925 | 291,49 |
| KT2-319 | 910,05 | 17,80 × 14,55 | 15,30 × 12,05 | 1,250 | 277,10 |
| **Toplam** | | | | | **1.980,30** |

İlk teslim 2.060,58 m³ idi. KT1-304 düşüşü: doğal arazi tarafında fazla pay (−28,99) + 319 ile çakışma (−39,66).

## Dolgu (şev geri dolgusu + temel içi)
- Kazı alanı = R1 kazı **üst alanı**; temel çevre alanı = kazı alanı − bina alanı.
- Çevre, taraf taraf **dikdörtgen şeritlere** bölünür (ÇEVRE_DOLGUSU); şerit genişliği = 0,60 + h; köşe karesi bir tarafa verilir.
- Hedef kot: komşu kazısı → onun tabanı; sonra yapılacak komşu bina → onun temel alt kotu; doğal arazi → subasman − 0,20;
  rezerv ya da komşu daha alçak → dolgu yok.
- Dolgunun kesiti **yamuk**: alt kenar 0,60 (düz pay), üst kenar 0,60 + H, yükseklik H = hedef − taban.
  Kesit = (0,60 + 0,60 + H) ÷ 2 × H. Hedef şev üstünü aşarsa üstüne şerit genişliği × (H − h) eklenir.
- Hacim = düz boy × kesit (+ köşe hacmi); **ortalama yükseklik = hacim ÷ şerit alanı**
  (köşesiz kenarda = kesit ÷ şerit genişliği; ör. 319/317 tarafı 0,540 ÷ 1,85 = 0,292). Tabloda Alan × ortalama yükseklik.
- Temel içi: tam dolgu H 1,25, temel üstü H 0,40 (kullanıcı alanları). Grobeton minhası (10 cm) düşülür; Net = Brüt − grobeton.
- Tablo DOLGU_CETVELI, hacimler 3 basamak; planda KOMSU_KOT ("… kotuna kadar"), ALAN_M2, GROBETON_M2; kesitte DOLGU_KESIT / DOLGU_TARAMA.

| KT2-315/316 (taban 911,25, şerit 1,73) | Alan m² | Ort. yük. | m³ |
|---|---|---|---|
| KT2-313/314 tarafı (→ 911,950) | 24,393 | 0,384 | 9,377 |
| KT1-300/301 tarafı (→ 912,250) | 40,015 | 0,621 | 24,833 |
| KT2-317/318 tarafı + KT1-302/303 köşesi (dolgu yok) | 30,379 | 0 | 0 |
| Doğal arazi tarafı (→ 912,500) | 40,015 | 0,865 | 34,628 |
| Temel çevre / temel içi / brüt | 134,802 | | 68,838 / 225,240 / 294,078 |
| Grobeton (5,710 + 13,980) × 0,10 / **Net** | | | 1,969 / **292,109** |

| KT2-319 (taban 910,05, şerit 1,85) | Alan m² | Ort. yük. | m³ |
|---|---|---|---|
| KT2-317/318 tarafı (→ 910,650) | 26,086 | 0,292 | 7,615 |
| KT1-304 tarafı (→ 910,550) | 24,601 | 0,213 | 5,236 |
| R531 / R520 rezerv tarafı (dolgu yok) | 30,714 | 0 | 0 |
| Doğal arazi tarafı (→ 911,300) | 24,604 | 0,795 | 19,570 |
| Temel çevre / temel içi / brüt | 106,005 | | 32,421 / 110,340 / 142,761 |
| Grobeton (3,620 + 6,992) × 0,10 / **Net** | | | 1,061 / **141,700** |

Net dolgu toplamı **433,809 m³**.

## Excel
- 164: kazı sayfalarında alanlar ROUND(,3), kübaj ROUND(,2); dolgu sayfasında yükseklik hücresi tam değer (görünüm 3 basamak) ki
  alan × yükseklik PDF hacmini birebir versin; ÖZET formülleri sayfa adlarına bağlı.
- 166: 11B–11G = 164 sayfaları; 17-BİNA KBJ ÖZETİ'nde önceki hakediş R1 değerleri, Bu Hakediş = ROUND(Toplam − Önceki, 2).

## Sıradaki bina hesabı (ileride kazılacak binalar) — kayıtlı yöntem
Kullanıcı istediğinde aynı mantıkla yapılır: ölçüler, şev kesimleri, kırmızı çizgiler (plan) ve 1-1 / 2-2 kesit uçları.

1. **Komşuları belirle** (261/1 temel planı, temeller arası boşluk 0,10 m). Her taraf için: komşu var mı, önce mi kazıldı, temel alt kotu.
   Önce kazılmamış komşu, rezerv ve doğal arazi tarafı normaldir (0,60 pay + 1/1 şev).
2. **Her tarafın şev altı / şev üstü** (temel yüzünden, + dışarı, − içeri):
   - normal: şev altı +0,60, şev üstü +0,60 + h
   - önce kazılan **alçak** komşu (kot farkı d = taban − komşu tabanı): şev altı = boşluk − 0,60 − d, şev üstü = şev altı − h (ters şev)
   - önce kazılan **yüksek** komşu (e = komşu tabanı − taban): şev altı = boşluk (komşu temel yüzünde dik), şev üstü = boşluk − 0,60 − (h − e);
     kesitte basamak: e kadar dik, komşu tabanında 0,60 yatay, komşunun 1/1 şevi
3. **Hacim ve h:** mükerrersiz kazı hacmi V (kesin: NetCAD; ön hesap: `araclar/tin_kazi.py`), h = V ÷ ((Üst + Alt) ÷ 2);
   ölçüler h'ye bağlı olduğu için birlikte çözülür (`araclar/r1_hesap.js`, A-CAD'in `KC.r1Kazi` çekirdeği).
4. **Çizim:** planda KÜBAJ_ALANI kapalı çerçeveler (temel / şev altı / şev üstü), komşu tarafında ters şev ya da basamak;
   kesit uçları kırmızı çizgilerle karşılıklı; krokiye taban kotları ("KT2-307/308 TABAN KOTU 913.75" gibi).
5. **Dolgu** (bina doldurulacaksa): şerit = 0,60 + h, kesit yamuk, hedef kot komşuya göre (`KC.r1Dolgu`).

**261/1 temel alt kotları:** alt sıra (KT2) 305/306 914,45 · 307/308 913,75 · 309/310 912,95 · 311/312 912,45 · 313/314 911,95 ·
315/316 911,25 · 317/318 910,65 · 319 910,05; üst sıra (KT1) 290/291 916,35 · 292/293 915,55 · 294/295 914,75 · 296/297 913,95 ·
298/299 913,05 · 300/301 912,25 · 302/303 911,35 · 304 910,55; rezerv R531 909,55, R520 909,95. Subasman = temel alt + 1,45.
Kazılanlar (sıra): 319, 315/316, 311/312, 307/308, 317/318, 304. Yerel eksen (tin_kazi.py): alt sıra u 0…14,10;
307/308 v −118,2…−96,8 · 309/310 −96,7…−75,3 · 311/312 −75,2…−53,8 · 313/314 −53,7…−32,3 · 315/316 −32,2…−10,8 · 317/318 −10,7…10,7 · 319 10,8…21,65.

**Örnek — KT2-309/310 sıradaki kazı (ön hesap, 09.12.2026):** komşular KT2-307/308 (913,75, 0,80 yüksek, kazılmış) ve KT2-311/312
(912,45, 0,50 alçak, kazılmış), diğer taraflar KT1-294/295 (yapılmadı) ve doğal arazi.
307 tarafı şev altı +0,10 / şev üstü −0,84 (dik + basamak); 311 tarafı −1,00 / −2,14 (ters şev); diğerleri +0,60 / +1,74.
Uzun kenar şev üstü 18,42 · kısa 17,58 · uzun şev altı 20,50 · kısa 15,30 · h 1,138 → 1,138 × (323,824 + 313,650) ÷ 2 = **362,72 m³**
(arazi modelinden; tek başına 429,54). Kesin değer için V NetCAD'den alınıp h yeniden hesaplanır.
