# Yol / parsel KSE ayırma (önce yol, sonra parsel)

`kse_ayir.py` NetCAD KSE dosyalarını bozmadan düzenler; değişmeyen satırlar bayt bayt aynı kalır, yeni noktalar dosyanın kendi sütun düzeninde yazılır, nokta silinmez.

## 1) Aynı eksen (ör. Yol 9 / 251-9)
```
python3 kse_ayir.py --yol-siyah YOL9_SYH.KSE --yol-kirmizi YOL9_KRMZ.KSE --yol-siyirma YOL9_SYRMA.KSE \
  --parsel-siyah 251_9_SYH.KSE --parsel-kirmizi 251_9_KRMZ.KSE --parsel-siyirma 251_9_SYRMA.KSE --cikis ayrilmis
```
- Yol kırmızısı, parselin bulunduğu bantta bölen şevi (parsel siyahı) izler: `yk' = clamp(ps, ys, yk)`.
- Parsel sıyırması, yolun sıyırma yaptığı yerde siyaha çıkar (sıyırma bir kez, yolda).
- Çıktı: düzenlenmiş yol kırmızısı ve parsel sıyırması KSE'leri + önce/sonra kazı-dolgu-sıyırma.

## 2) Farklı eksen (ör. Yol 2 / 267-1): parsel ekseninde şev dibi
```
python3 kse_ayir.py --parsel-siyah 267_1_SYH.KSE --parsel-kirmizi 267_1_KRMZ.KSE --parsel-siyirma 267_1_SYRMA.KSE \
  --zemin 267_1_HAM_SIYAH.KSE --yol-tarafi sag --cikis ayrilmis      # şev dibi otomatik
# ya da elle işaretlenen şev dibi:  --sevdibi sev_dibi.txt   (satır: KM;ofset)
```
- Şev dibi = parsel siyahının (yol proje şevi) araziden ayrıldığı nokta. Şev dibinden yol tarafında parsel sıyırması parsel siyahını izler.
- Bulunan şev dipleri `sev_dibi.txt` olarak yazılır; elle düzeltilip `--sevdibi` ile yeniden çalıştırılabilir.

Hesap: kazı = sıyırma tabanı → kırmızı (altta), dolgu = sıyırma tabanı → kırmızı (üstte), sıyırma = siyah → sıyırma tabanı;
ortalama alan, alanlar 2 hane. Sonuç NetCAD'de teyit edilir.

Yol 9 / 251-9 (HKDS_4 KSE'leri): yol kazısı 4.888 → 3.913 m³ (yüzey hesabı 3.954; fark kırmızının şevi izlememesinden),
yol dolgu 2.052 → 2.038, yol sıyırma 491,8 aynı; parsel sıyırma 761 → 743, dolgu 3.118 → 3.100.
