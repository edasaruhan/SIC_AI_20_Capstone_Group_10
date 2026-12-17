# Veri Hazırlama, Özellik Mühendisliği ve Model Keşfi

## Proje: İklim Değişikliği Altında Kahverengi Kokarca Risk Haritası

Samsung Innovation Campus – Yapay Zekâ Capstone Projesi · Grup 10 · Aralık 2026
Hazırlayan: İremsultan Geyik

Kodlar: [`1_kokarca_model.ipynb`](1_kokarca_model.ipynb) (veri toplama, temizleme, ilk model) ve [`2_betimsel_analiz_ve_donemler.ipynb`](2_betimsel_analiz_ve_donemler.ipynb) (betimsel analiz, iki gelecek dönemi ve bu ödevdeki A, B, C hücreleri).

---

# Bölüm 1: Veri Hazırlama ve Özellik Mühendisliği

## 1. Genel bakış

Projemiz, kahverengi kokarcanın Türkiye'de iklim açısından nerelerde yaşayabileceğini tahmin eden bir tür dağılım modeli kuruyor. Bu tür modellerde başarıyı belirleyen şey algoritmadan çok veridir. Kayıtların çoğu vatandaş gözlemi olduğu için veri, böceğin nerede yaşadığı kadar insanların nerede fotoğraf çektiğini de yansıtıyor. Bu aşamada üç şey yaptık:

1. Ham kayıtları temizleyip örnekleme yanlılığını azalttık.
2. Modelin öğreneceği hedefi tanımladık: kokarca kaydı (1) ve arka plan noktası (0).
3. İklim değişkenlerini seçtik ve bu seçimi bir deneyle sınadık.

Bu aşamadaki iki karar, sonuçları doğrudan değiştirdi. Ülke başına sınır konmasaydı model Avrupa'nın iklimini öğrenirdi. Gelecek iklim verisindeki boş kıyı kareleri doldurulmasaydı model "risk artıyor" diye yanlış bir sonuca varacaktı.

## 2. Veri toplama

| Veri | Kaynak | Toplama yöntemi | Boyut |
| --- | --- | --- | --- |
| Kokarca kayıtları, dünya | GBIF Occurrence API | Ülke ülke sayfalı indirme (sayfa başına 300 kayıt, ülke başına en fazla 1.500) | 77 ülke, 30.084 kayıt |
| Kokarca kayıtları, Türkiye | GBIF Occurrence API | Aynı yöntem, eğitimden ayrı tutuldu | 337 ham kayıt |
| Bugünkü iklim | WorldClim 2.1, 1970–2000 | 10 yay dakikası (~18 km) GeoTIFF, 19 biyoiklim katmanı | 19 raster |
| Gelecek iklim | WorldClim CMIP6 | 3 iklim modeli × 2 senaryo × 2 dönem | 12 raster |

Toplama sırasında üç ön işleme adımı uygulandı: Yalnızca koordinatı olan ve GBIF'in coğrafi sorun işaretlemediği kayıtlar istendi (`hasCoordinate=true`, `hasGeospatialIssue=false`). Konum hatası 5 km'den büyük kayıtlar indirilirken atlandı. Türkiye, model hiç görmeden test edilebilsin diye eğitim listesinden çıkarıldı. İndirilen her tablo Google Drive'a önbellek olarak kaydedildi. Böylece Colab oturumu kapansa da veri kaybolmuyor ve sonuçlar tekrar üretilebiliyor.

## 3. Veri temizleme

| Sorun | Yaklaşım | Sonuç |
| --- | --- | --- |
| **Konum hatası** | Konum hatası 5 km'den büyük kayıtlar elendi. Hata değeri boş olan kayıtlar tutuldu. | Türkiye'de 44 kayıt elendi |
| **Tekrarlanan gözlemler** (aynı parkta onlarca fotoğraf) | 5 km'lik ızgarada her kareden tek kayıt tutuldu (mekânsal inceltme). | Dünya: 30.084 → 10.536; Türkiye: 293 → 105 |
| **Bir ülkenin baskın olması** | Ülke başına en fazla 1.500 kayıt alındı. | En büyük 3 ülkenin payı %25,7'ye indi |
| **Eksik iklim değeri** (denize düşen noktalar) | İklim değeri boş olan noktalar elendi. | Son veride eksik değer: 0 (eğitim, arka plan ve test setlerinin üçünde de) |
| **Gelecek iklimde boş kıyı kareleri** (335 kare, %9) | En yakın komşu karenin değeriyle dolduruldu (BallTree, haversine). | "Uygun alan artıyor" şeklindeki hatalı sonuç düzeldi |
| **Aykırı değerler** | İstatistiksel aykırı değer temizliği yapılmadı. Uç iklim değerleri (çok soğuk, çok kurak) gerçek ve model türün sınırlarını tam da bunlardan öğreniyor. Hatalı konumlar yukarıdaki konum filtresiyle temizlendi. | — |

## 4. Keşifçi veri analizi

Ayrıntılı analiz önceki teslimde (README.md, "Betimsel analiz") yer alıyor. Öne çıkan bulgular:

- **Ülke dağılımı:** Temizlikten sonra eğitim verisi 73 ülkeden geliyor. Anavatandan (Japonya, Çin, Güney Kore, Tayvan) 1.774 nokta var. Bu sayede model, türün sıcak ve nemli Asya iklimlerini de öğreniyor.

![Eğitim verisinde ilk 15 ülke](ulke_dagilimi.png)

- **Türkiye test seti:** 105 noktanın 34'ü (%32) İstanbul'dan. Yılı bilinen 104 noktanın 81'i 2024–2026 kayıtları. Bu yüzden ayrıca "İstanbul hariç" bir test yapıyoruz.

![Türkiye test noktalarının yıllara göre dağılımı](turkiye_yil.png)

- **İklim farkı:** Kokarca noktaları, arka plana göre çok soğuk kışlardan ve kurak yazlardan uzak duruyor. En kurak çeyreğin yağışı, kokarca noktalarında medyan 147 mm, arka planda 88 mm. Türkiye kayıtları ise eğitim verisinin sıcak ve kuru ucunda kalıyor.

## 5. Özellik mühendisliği

### 5.1 Hedef değişkenin tanımı

Elimizde sadece "kokarca burada görüldü" kayıtları var, "burada kokarca yok" bilgisi yok. Bu yüzden hedefi şöyle kurduk:

- **1:** Temizlenmiş kokarca kaydı (10.536 nokta)
- **0:** Kayıtlara en fazla 300 km uzaklıktan seçilen 20.000 rastgele kara noktası (arka plan)

*Gerekçe:* 300 km sınırı, arka planı kokarcanın ulaşabildiği bölgelerle sınırlıyor. Model böylece "dünyanın neresi farklı?" sorusunu değil, "kokarcanın yaşadığı yerler çevresinden nasıl ayrılıyor?" sorusunu öğreniyor. Bunun bir sonucu var: Modelin çıktısı bir olasılık değil, göreli bir uygunluk skoru.

### 5.2 Girdi değişkenleri

WorldClim'in 19 biyoiklim değişkeni, aylık sıcaklık ve yağış verisinden türetilmiş hazır özelliklerdir. Bunlardan türün biyolojisiyle doğrudan ilgili 8'ini seçtik:

| Kod | Değişken | Biyolojik gerekçe |
| --- | --- | --- |
| BIO1 | Yıllık ortalama sıcaklık | Genel sıcaklık düzeyi, yılda kaç nesil verilebileceği |
| BIO5 | En sıcak ayın en yüksek sıcaklığı | Aşırı sıcak stresi |
| BIO6 | En soğuk ayın en düşük sıcaklığı | Kışı atlatabilme |
| BIO10 | En sıcak çeyreğin ortalaması | Üreme dönemi sıcaklığı |
| BIO11 | En soğuk çeyreğin ortalaması | Kışlama koşulları |
| BIO12 | Yıllık yağış | Konukçu bitkilerin varlığı |
| BIO15 | Yağış mevsimselliği | Yağışın yıl içinde dengeli olup olmadığı |
| BIO17 | En kurak çeyreğin yağışı | Yaz kuraklığı |

**Bilerek eklemediğimiz özellikler:** Enlem, boylam ve ülke bilgisi modele girdi olarak verilmedi. Verilseydi model "kokarca Avrupa'da yaşar" gibi coğrafi bir kural öğrenirdi. Bu durumda model hem Türkiye'ye hem de gelecek iklimlere aktarılamazdı. Sadece iklim değişkenleri kullanıldığı için aynı model 2040 ve 2060 iklimine uygulanabiliyor.

### 5.3 Korelasyon analizi ve özellik seçimi deneyi

19 değişkenin korelasyonunu 30.536 eğitim noktası üzerinde inceledik (Hücre A).

![19 biyoiklim değişkeni arasındaki korelasyon](korelasyon_19.png)

**Bulgu:** 19 değişken içinde |r| ≥ 0,9 olan 6 çift var ve bunların 3'ü seçtiğimiz 8 değişkenin içinde. Seçili değişkenler arasında |r| ≥ 0,8 olan çiftler:

| Çift | r |
| --- | --- |
| BIO6 – BIO11 | 0,98 |
| BIO5 – BIO10 | 0,95 |
| BIO1 – BIO11 | 0,93 |
| BIO1 – BIO6 | 0,87 |
| BIO1 – BIO10 | 0,87 |

Yani 8 değişken birbirinden bağımsız değil. Bu yüzden şunu test ettik: Birbirine çok benzeyen değişkenler elenirse model iyileşir mi? (Hücre C). Öncelik sırasıyla ilerleyip seçilmiş değişkenlerden hiçbiriyle |r| ≥ 0,8 olmayan değişkenleri tuttuk. Sonuç 5 değişkenli bir set oldu: BIO6, BIO5, BIO17, BIO12, BIO15.

| Değişken seti | Mekânsal CV AUC | Türkiye AUC | Türkiye AUC (İstanbul hariç) |
| --- | --- | --- | --- |
| **8 değişken** | **0,849 ± 0,034** | **0,894** | **0,885** |
| 5 değişken | 0,841 ± 0,038 | 0,884 | 0,862 |

**Karar:** 8 değişkende kalıyoruz. Üç testin üçünde de 8 değişkenli set daha iyi. En büyük fark, İstanbul hariç testte (0,023). Elenen değişkenler ikizlerine çok benzese de modele küçük ama gerçek bir bilgi katıyor. Ağaç modelleri birbirine benzeyen değişkenlerle tahmin açısından sorunsuz çalışır. Korelasyonun bizim için tek sonucu şu: Değişken önemi yorumlanırken dikkatli olmak gerekiyor (bkz. Model değerlendirme).

### 5.4 Örnekleme ağırlığı yerine inceltme

Vatandaş gözlemlerindeki yanlılığı düzeltmenin iki yolu var: Kayıtları ağırlıklandırmak ya da inceltmek. İnceltmeyi seçtik, çünkü sonucu doğrudan görülebiliyor (30.084 → 10.536 nokta) ve modelden bağımsız. Böylece aynı temiz veri hem HGB'de hem rastgele ormanda hem de baseline'larda kullanılabiliyor.

## 6. Veri dönüşümü

**Ölçekleme ve normalizasyon:** Uygulanmadı. Kullandığımız modeller (HistGradientBoosting, rastgele orman) karar ağacı tabanlı. Ağaçlar her değişkeni kendi içinde eşik değerlerle böler, bu yüzden değişkenlerin ölçeği sonucu değiştirmez. Bunu Hücre B'de bir deneyle doğruladık:

| Model | Türkiye AUC |
| --- | --- |
| HGB, ölçeklemesiz | 0,894 |
| HGB, StandardScaler ile | 0,894 |

```python
# Ölçekleme denemesi: ağaç modelleri ölçeklemeden etkilenmez
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
olcekli = make_pipeline(StandardScaler(), HistGradientBoostingClassifier(
    learning_rate=0.03, max_iter=200, random_state=42)).fit(X, y)
roc_auc_score(test.y, olcekli.predict_proba(test[hv])[:, 1])   # -> 0.894 (ölçeklemesizle aynı)
```

**Kodlama (encoding):** Gerekmedi, çünkü modele giren 8 değişkenin hepsi sayısal. Ülke ve il gibi kategorik bilgiler sadece analiz ve gruplama için kullanıldı, modele girdi olarak verilmedi.

**Birim ve eksik değer dönüşümleri:**
- WorldClim 2.1'de sıcaklıklar doğrudan °C, yağış mm cinsinden. Eski sürümlerdeki gibi 10'a bölmeye gerek yok.
- Raster dosyalarındaki "veri yok" kodları (çok büyük negatif sayılar) `NaN`'a çevrildi.

```python
# Raster'dan nokta değeri okuma: "veri yok" kodlarını NaN'a çevir
with rasterio.open(f"wc/wc2.1_10m_bio_{k}.tif") as src:
    v = np.array([x[0] for x in src.sample(xy)], dtype=float)
    if src.nodata is not None:
        v[np.isclose(v, src.nodata)] = np.nan
    v[v < -1e30] = np.nan        # WorldClim deniz pikselleri
```

---

# Bölüm 2: Model Keşfi

## 1. Model seçimi

Problem, sayısal 8 girdili, 30.536 satırlık bir ikili sınıflandırma. Dört yöntemi karşılaştırdık:

| Yöntem | Neden denendi | Güçlü yönü | Zayıf yönü |
| --- | --- | --- | --- |
| Mesafe kuralı (baseline) | "Kokarca bilinen kayıtların yakınında olur" varsayımını test etmek | Çok basit, iklim bilgisi gerektirmiyor | İklimi hiç kullanmıyor; yeni bölgelere ve geleceğe uygulanamıyor |
| Bioclim (baseline) | Klasik iklim zarfı yöntemi | Anlaşılır | Değişkenler arası etkileşimi görmüyor |
| Rastgele orman | Valavi vd. (2022) karşılaştırmasında en iyi yöntemler arasında | Sağlam, aşırı öğrenmeye dirençli | Daha yavaş, model dosyası büyük |
| **HistGradientBoosting (seçilen)** | Tablo verisinde güçlü ve hızlı | Doğrusal olmayan ilişkileri ve etkileşimleri öğreniyor; hızlı; scikit-learn içinde | Eğitimde görülmeyen iklim değerlerinde tahmini sabitleniyor (ekstrapolasyon zayıflığı); eksik değerleri sessizce işliyor |

**Neden HGB?** Mekânsal çapraz doğrulamada HGB (0,849) ve rastgele orman (0,851) istatistiksel olarak aynı seviyede. Türkiye testinde HGB biraz daha iyi (0,894'e karşı 0,886), ama güven aralıkları örtüşüyor. HGB'yi üç pratik nedenle seçtik: Daha hızlı eğitiliyor, model dosyası çok daha küçük (bu, Streamlit uygulaması için önemli) ve önceki aşamalardaki bütün analizler bu modelle yapıldı. Zayıf yönlerine karşı iki önlem aldık: Tahminden önce eksik değer kontrolü yapıyoruz ve ekstrapolasyon alanlarını haritada işaretleyeceğiz.

## 2. Model eğitimi

### 2.1 Mekânsal çapraz doğrulama

Rastgele çapraz doğrulama bu problemde yanıltıcı olur. Birbirine birkaç kilometre uzaklıktaki iki nokta biri eğitimde, diğeri testte yer alırsa, model ezberleyerek yüksek skor alır. Roberts vd. (2017), mekânsal yapısı olan verilerde rastgele çapraz doğrulamanın tahmin hatasını ciddi biçimde olduğundan küçük gösterdiğini ve blok çapraz doğrulamanın neredeyse her durumda daha uygun olduğunu gösterdi. Bu yüzden **mekânsal blok çapraz doğrulama** kullandık:

- Dünya 10° × 10°'lik karelere bölündü. Eğitim verisi 107 farklı bloğa düşüyor.
- `GroupKFold` ile 5 katman oluşturuldu. Aynı bloktaki bütün noktalar her zaman aynı katmanda kalıyor.
- Her ayar 5 kez eğitildi. Her seferinde model, hiç görmediği bölgelerde test edildi.

```python
# Mekânsal bloklar: 10x10 derecelik kareler. Aynı karedeki noktalar aynı katmanda kalır.
grup = (np.floor(latlon.lat / 10) * 100 + np.floor(latlon.lon / 10)).astype(int).values
cv = GroupKFold(n_splits=5)
skor = cross_val_score(HistGradientBoostingClassifier(learning_rate=0.03, max_iter=200, random_state=42),
                       X, y, groups=grup, cv=cv, scoring="roc_auc")
```

### 2.2 Hiperparametre araması

| Model | Denenen değerler | Sabit ayarlar |
| --- | --- | --- |
| HGB | öğrenme hızı: 0,03 / 0,05 / 0,1 · en fazla iterasyon: 200 / 300 / 500 (9 ayar) | random_state=42, erken durdurma açık (varsayılan) |
| Rastgele orman | en fazla derinlik: sınırsız / 15 · yaprak başına en az örnek: 1 / 5 (4 ayar) | 200 ağaç, class_weight="balanced_subsample" (sınıf dengesizliğine karşı) |

![Hiperparametre araması sonuçları](cv_karsilastirma.png)

**Sonuç:** 13 ayarın hepsi 0,844 ile 0,851 arasında. Bu fark, katmanlar arasındaki dalgalanmadan (±0,03–0,04) çok daha küçük. Yani model ayarlara duyarlı değil, kararlı. Her model için en yüksek CV skorunu veren ayarı seçtik:

- **HGB:** öğrenme hızı 0,03, en fazla 200 iterasyon (CV AUC 0,849 ± 0,034)
- **Rastgele orman:** derinlik 15, yaprak başına en az 5 örnek (CV AUC 0,851 ± 0,039)

Ayarlar Türkiye testine bakılarak değil, çapraz doğrulamaya göre seçildi. Türkiye testi, sadece son değerlendirme için kullanıldı.

**Önceki aşamayla fark:** Önceki teslimlerde model elle seçilmiş ayarlarla (öğrenme hızı 0,05, 300 iterasyon) eğitilmişti ve Türkiye AUC'si 0,904'tü. Yeni ayarlarla Türkiye AUC'si 0,894. İki değerin %95 güven aralıkları örtüşüyor, yani anlamlı bir fark yok. Risk haritaları bir sonraki aşamada yeni modelle güncellenecek.

### 2.3 Son eğitim

Seçilen ayarlarla model bütün eğitim verisiyle (10.536 kokarca + 20.000 arka plan noktası) yeniden eğitildi. Uygun/uygun değil ayrımı için eşik, eğitimdeki kokarca noktalarının %90'ını "uygun" sayan skor olarak belirlendi (10. yüzdelik). HGB için bu eşik 0,379.

## 3. Model değerlendirme

### 3.1 Ölçütler

- **AUC (ROC eğrisi altındaki alan):** Ana ölçüt. Modelin bir kokarca noktasına rastgele bir noktadan daha yüksek skor verme olasılığı. Eşikten bağımsız olduğu için tür dağılım modellerinde standart.
- **Bootstrap %95 güven aralığı:** 500 tekrarla hesaplandı. 105 test noktası az olduğu için tek bir AUC değeri yanıltıcı olabilir.
- **Duyarlılık ve özgüllük:** Belirlenen eşikte karışıklık matrisinden hesaplandı.
- **Doğruluk (accuracy) kullanılmadı.** Test setinde 105 kokarcaya karşı 2.000 rastgele nokta var. Her şeye "uygun değil" diyen bir model bile %95 doğruluk alırdı.

### 3.2 Türkiye bağımsız testi

Model Türkiye'yi hiç görmeden eğitildi. Test: 105 Türkiye kokarca noktası ve Türkiye'den 2.000 rastgele kara noktası.

| Yöntem | Türkiye AUC | %95 güven aralığı |
| --- | --- | --- |
| Mesafe kuralı | 0,693 | 0,658 – 0,728 |
| Bioclim | 0,803 | 0,761 – 0,840 |
| Rastgele orman | 0,886 | 0,858 – 0,911 |
| **HistGradientBoosting** | **0,894** | **0,871 – 0,916** |

![ROC eğrileri – Türkiye testi](roc_turkiye.png)

İki makine öğrenmesi modeli de iki baseline'ı açık farkla geçiyor. HGB'nin güven aralığının alt sınırı (0,871), Bioclim'in üst sınırından (0,840) yüksek. Bu da iklim değişkenlerini birlikte öğrenen bir modelin, basit bir iklim zarfından gerçekten daha iyi olduğunu gösteriyor.

### 3.3 Karışıklık matrisi

![Karışıklık matrisi – HGB](karisiklik_hgb.png)

| | Tahmin: uygun değil | Tahmin: uygun |
| --- | --- | --- |
| **Gerçek: rastgele nokta** | 1.659 (doğru negatif) | 341 (yanlış pozitif) |
| **Gerçek: kokarca** | 20 (yanlış negatif) | 85 (doğru pozitif) |

- **Duyarlılık: %81.** 105 kokarca noktasının 85'i bulundu.
- **Özgüllük: %83.** 2.000 rastgele noktanın 1.659'u doğru elendi.
- Rastgele orman: duyarlılık %80, özgüllük %86. HGB'ye çok yakın.

**Yorum:** 341 yanlış pozitif yüksek görünebilir, ama rastgele noktalar "kokarca yok" demek değil, sadece "kayıt yok" demek. Tür Türkiye'de hâlâ yayılıyor. Bu noktaların bir kısmı iklim açısından gerçekten uygun ama henüz kokarcanın ulaşmadığı yerler olabilir. Bir erken uyarı aracı için de önemli olan, mevcut kayıtların büyük kısmını yakalamak (yüksek duyarlılık). 20 yanlış negatifin hangi bölgelerde olduğu bir sonraki aşamada incelenecek. Önceki analizde Ege'deki kayıtların düşük tahmin edildiğini görmüştük.

### 3.4 Sağlamlık

| Test | HGB AUC |
| --- | --- |
| Türkiye testi (tamamı) | 0,894 |
| İstanbul kayıtları hariç | 0,885 |
| Mekânsal 5 katlı CV (dünya) | 0,849 ± 0,034 |

İstanbul kayıtları çıkarıldığında AUC sadece 0,009 düşüyor. Yani model başarısını İstanbul'daki yoğun gözlemlere borçlu değil.

### 3.5 Değişken önemi

![Değişken önemi – HGB](degisken_onemi.png)

Permütasyon yöntemiyle hesaplandı: Bir değişkenin değerleri karıştırılınca Türkiye testindeki AUC ne kadar düşüyor?

| Değişken | AUC düşüşü |
| --- | --- |
| BIO17 En kurak çeyreğin yağışı | 0,086 |
| BIO5 En sıcak ayın en yüksek sıcaklığı | 0,065 |
| BIO10 En sıcak çeyreğin ortalaması | 0,035 |
| BIO1 Yıllık ortalama sıcaklık | 0,029 |
| BIO6 En soğuk ayın en düşük sıcaklığı | 0,025 |
| BIO15 Yağış mevsimselliği | 0,011 |
| BIO12 Yıllık yağış | −0,001 |
| BIO11 En soğuk çeyreğin ortalaması | −0,004 |

**Yorum:** Türkiye'de kokarcanın dağılımını en çok yaz kuraklığı ve yaz sıcaklığı belirliyor. Bu bulgu, modelin Ege ve Akdeniz gibi kurak yazı olan bölgeleri neden uygun bulmadığını açıklıyor. **Dikkat:** BIO11 ve BIO12'nin sıfır görünmesi, önemsiz oldukları anlamına gelmiyor. BIO11'in neredeyse aynı bilgiyi taşıyan bir ikizi var (BIO6, r = 0,98). Biri karıştırıldığında model bilgiyi ikizinden alıyor. Hücre C'deki deney de bu değişkenleri çıkarmanın modeli kötüleştirdiğini gösterdi.

## 4. Kod

Bütün kodlar GitHub'daki iki Colab defterinde. Aşağıda en önemli kısımlar açıklamalarıyla birlikte veriliyor.

### 4.1 Veri toplama ve temizleme

```python
URL = "https://api.gbif.org/v1/occurrence/search"
TEMEL = {"scientificName": "Halyomorpha halys", "hasCoordinate": "true",
         "hasGeospatialIssue": "false"}          # sadece coğrafi sorunu olmayan kayıtlar

def cek(ulke, maks=1500):
    """Bir ülkenin kayıtlarını 300'lük sayfalarla indir; ülke başına en fazla 1.500 kayıt."""
    rows, off = [], 0
    while off < maks:
        r = requests.get(URL, params={**TEMEL, "country": ulke, "limit": 300,
                                      "offset": off}, timeout=60).json()
        for o in r["results"]:
            u = o.get("coordinateUncertaintyInMeters")
            if u is not None and u > 5000:        # konum hatası 5 km'den büyükse atla
                continue
            rows.append({"lat": o["decimalLatitude"], "lon": o["decimalLongitude"],
                         "yil": o.get("year"), "ulke": ulke})
        if r["endOfRecords"]:
            break
        off += 300
    return rows

# 5 km inceltme: her 5 km'lik karede tek kayıt tut (boylam aralığı enleme göre düzeltilir)
d = 5 / 111.0
dunya["hucre"] = (np.floor(dunya["lat"] / d).astype(int).astype(str) + "_" +
                  np.floor(dunya["lon"] / (d / np.cos(np.radians(dunya["lat"])))).astype(int).astype(str))
dunya_i = dunya.drop_duplicates("hucre")
```

### 4.2 Arka plan noktaları (hedef değişkenin 0 sınıfı)

```python
# Kokarca kayıtlarına en fazla 300 km uzaklıkta rastgele noktalar üret
rng = np.random.default_rng(42)
agac = BallTree(np.radians(dunya_k[["lat", "lon"]].values), metric="haversine")
aday = pd.DataFrame({"lat": rng.uniform(-50, 70, 300000), "lon": rng.uniform(-180, 180, 300000)})
mesafe, _ = agac.query(np.radians(aday[["lat", "lon"]].values), k=1)
aday = aday[mesafe[:, 0] * 6371 <= 300]
aday = aday[~(aday.lon.between(25.5, 45) & aday.lat.between(35.5, 42.5))]   # Türkiye test için hariç
arka = iklim_ekle(aday).dropna(subset=hv).sample(20000, random_state=42)    # denize düşenler elenir
```

### 4.3 Hiperparametre araması

```python
hgb_izgara = [{"learning_rate": lr, "max_iter": mi}
              for lr, mi in itertools.product([0.03, 0.05, 0.1], [200, 300, 500])]
for p in hgb_izgara:
    sk = cross_val_score(HistGradientBoostingClassifier(random_state=42, **p),
                         X, y, groups=grup, cv=cv, scoring="roc_auc")   # mekânsal 5 katlı CV
    print(p, round(sk.mean(), 3), "±", round(sk.std(), 3))
```

### 4.4 Değerlendirme: AUC, bootstrap, karışıklık matrisi

```python
# Bootstrap: test setini 500 kez yeniden örnekle, AUC'nin %95 aralığını bul
for _ in range(500):
    s = pd.concat([pos.sample(len(pos), replace=True), neg.sample(len(neg), replace=True)])
    boot.append(roc_auc_score(s.y, s["HGB"]))
alt, ust = np.percentile(boot, [2.5, 97.5])

# Eşik: eğitimdeki kokarca noktalarının %90'ını "uygun" sayan skor
esik = np.percentile(hgb.predict_proba(dunya_k[hv])[:, 1], 10)
tn, fp, fn, tp = confusion_matrix(test.y, (test["HGB"] >= esik).astype(int)).ravel()
duyarlilik, ozgulluk = tp / (tp + fn), tn / (tn + fp)
```

---

## Özet

| Aşama | Karar | Gerekçe |
| --- | --- | --- |
| Temizleme | 5 km inceltme, ülke başına 1.500 sınırı, konum hatası ≤ 5 km | Vatandaş gözlemi yanlılığını azaltmak |
| Hedef | Kokarca kaydı = 1, 300 km içinden arka plan = 0 | "Kayıt yok" bilgisi olmadığı için |
| Özellikler | 8 biyoiklim değişkeni; enlem, boylam ve ülke yok | Biyolojik anlam; 5 değişkenli set deneyde daha kötü çıktı; geleceğe aktarılabilirlik |
| Dönüşüm | Ölçekleme ve kodlama yok | Ağaç modelleri ölçekten etkilenmiyor (deneyle doğrulandı); kategorik girdi yok |
| Model | HistGradientBoosting (öğrenme hızı 0,03, 200 iterasyon) | Rastgele ormanla eşit başarı, daha hızlı ve hafif |
| Doğrulama | Mekânsal blok CV + Türkiye bağımsız testi | Yakın noktaların sonucu şişirmesini önlemek |
| Sonuç | Türkiye AUC 0,894 (0,871–0,916); duyarlılık %81, özgüllük %83 | İki baseline'ı da anlamlı farkla geçiyor |

## Kaynakça

- Elith, J., Leathwick, J. R. ve Hastie, T. (2008). A working guide to boosted regression trees. *Journal of Animal Ecology*, 77(4), 802–813.
- Fick, S. E. ve Hijmans, R. J. (2017). WorldClim 2: New 1-km spatial resolution climate surfaces for global land areas. *International Journal of Climatology*, 37(12), 4302–4315.
- Pedregosa, F. vd. (2011). Scikit-learn: Machine learning in Python. *Journal of Machine Learning Research*, 12(85), 2825–2830.
- Roberts, D. R. vd. (2017). Cross-validation strategies for data with temporal, spatial, hierarchical, or phylogenetic structure. *Ecography*, 40(8), 913–929. doi:10.1111/ecog.02881
- Valavi, R., Guillera-Arroita, G., Lahoz-Monfort, J. J. ve Elith, J. (2022). Predictive performance of presence-only species distribution models: A benchmark study with reproducible code. *Ecological Monographs*, 92(1), e01486.
- Zhu, G., Bu, W., Gao, Y. ve Liu, G. (2012). Potential geographic distribution of brown marmorated stink bug invasion (*Halyomorpha halys*). *PLoS ONE*, 7(2), e31246.
- GBIF.org. *Halyomorpha halys* kayıtları, GBIF Occurrence API, erişim Kasım 2026.
