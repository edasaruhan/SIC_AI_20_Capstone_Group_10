# Model İyileştirme ve Test Teslimi

**Proje:** İklim Değişikliği Altında Kahverengi Kokarca (*Halyomorpha halys*) Risk Haritası
**Grup:** SIC AI 20 – Grup 10 · **Hazırlayan:** İremsultan Geyik
**Defter:** `3_model_iyilestirme_ve_test.ipynb` (Hücre 0, D, E ve iki yazdırma/paketleme hücresi)

---

# Bölüm 1 – Model İyileştirme (Model Refinement)

## 1. Genel bakış

Önceki aşamada (Veri Hazırlama ve Model Keşfi) dört yöntemi karşılaştırdık ve HistGradientBoosting (HGB) modelini `learning_rate=0.03`, `max_iter=200` ayarıyla seçtik. Bu aşamada beş soruya yanıt aradık:

1. Çapraz doğrulama (CV) stratejimiz modelin başarısını gerçekçi ölçüyor mu?
2. Ağaç yapısı ve düzenlileştirme ayarları sonucu iyileştiriyor mu?
3. HGB ile Rastgele Orman'ı birleştirmek (ensemble) işe yarıyor mu?
4. Sekiz iklim değişkeninin hepsi gerekli mi?
5. Önceki test setinde bir hata var mı?

**Kural:** Bu bölümdeki bütün seçimler yalnızca mekânsal çapraz doğrulamaya göre yapıldı. Türkiye test setine, son model seçildikten sonra bir kez bakıldı. Böylece test seti, model seçimine karışmadan bağımsız kaldı.

**Seçim kuralı:** Bir değişiklik CV AUC'yi en az **0,005** artırmıyorsa eklenmedi. Katmanlar arası standart sapma yaklaşık 0,03–0,04. Bundan çok daha küçük bir kazanç gürültü sayılır ve modeli karmaşıklaştırmaya değmez.

## 2. Başlangıç değerlendirmesi ve iyileştirme alanları

Önceki aşamanın sonuçları şöyleydi:

| Ölçüt | Değer |
|---|---|
| Mekânsal CV AUC (10° bloklar, 5 katman) | 0,849 ± 0,034 |
| Türkiye bağımsız test AUC | 0,894 [%95 GA 0,871–0,916] |
| Duyarlılık / özgüllük (eşik 0,379) | 0,81 / 0,83 |
| Kaçırılan Türkiye kaydı | 20 / 105 |

Bu sonuçlardan iyileştirmeye açık dört alan çıktı:

- **Ayarlar:** Sadece `learning_rate` ve `max_iter` denenmişti. Ağaç yapısı (`max_leaf_nodes`, `min_samples_leaf`) ve düzenlileştirme (`l2_regularization`) hiç denenmemişti.
- **Ensemble:** HGB ve RF'nin CV sonuçları birbirine çok yakındı (0,849 ve 0,851). İkisini birleştirmek denenmemişti.
- **Değişken seçimi:** Önceki aşamadaki test, 8 değişkeni tek bir 5 değişkenli setle karşılaştırmıştı. Değişkenlerin tek tek katkısı bilinmiyordu.
- **Test seti:** Türkiye testindeki 2.000 "rastgele nokta" Türkiye'yi içine alan bir dikdörtgenden seçilmişti. Bu dikdörtgen komşu ülkelerin topraklarını da içeriyordu (bkz. Bölüm 2.2).

## 3. İyileştirme teknikleri

| Teknik | Ne yapıldı |
|---|---|
| Hiperparametre ince ayarı | 13 HGB ayarı (ağaç yapısı, düzenlileştirme, sınıf ağırlığı) |
| Farklı algoritma / ensemble | HGB + Rastgele Orman olasılık ortalaması, aynı CV katmanlarında |
| CV stratejisi analizi | Rastgele bölme ve 5°, 10°, 20° mekânsal bloklar karşılaştırıldı |
| Değişken seçimi | Her değişken tek tek çıkarıldı (drop-one), CV AUC değişimi ölçüldü |
| Test seti düzeltmesi | Rastgele noktalar il sınırları içinden yeniden seçildi |

## 4. Hiperparametre ayarı

Öğrenme oranı (0,03) ve ağaç sayısı (200) sabit tutuldu. Diğer ayarlar ızgara aramasıyla denendi: `max_leaf_nodes` ∈ {15, 31, 63}, `min_samples_leaf` ∈ {20, 100}, `l2_regularization` ∈ {0, 1}. Buna `class_weight="balanced"` denemesi eklendi. Toplam 13 ayar × 5 katman = 65 model eğitildi.

| max_leaf_nodes | min_samples_leaf | l2 | CV AUC |
|---|---|---|---|
| 15 | 20 | 0 | 0,846 ± 0,039 |
| 15 | 20 | 1 | 0,847 ± 0,039 |
| 15 | 100 | 0 | 0,847 ± 0,039 |
| 15 | 100 | 1 | 0,847 ± 0,040 |
| **31** | **20** | **0** | **0,849 ± 0,034** (varsayılan, mevcut model) |
| 31 | 20 | 1 | 0,849 ± 0,034 |
| 31 | 100 | 0 | 0,848 ± 0,037 |
| 31 | 100 | 1 | 0,849 ± 0,037 |
| 63 | 20 | 0 | 0,846 ± 0,034 |
| 63 | 20 | 1 | 0,847 ± 0,034 |
| 63 | 100 | 0 | 0,847 ± 0,036 |
| 63 | 100 | 1 | 0,849 ± 0,037 |
| 31 | 20 | 0 + `class_weight="balanced"` | 0,849 ± 0,036 |

**Bulgu:** 13 ayarın hepsi 0,846–0,849 aralığında kaldı. En iyi ayar ile en kötü ayar arasındaki fark 0,003. Bu fark, katmanlar arası standart sapmanın onda biri kadar. Yani bu veride ayarlar başarıyı belirlemiyor. Sonucu belirleyen, verinin kendisi ve iklimin ne kadar iyi temsil edildiği.

**Karar:** Hiçbir ayar 0,005'lik eşiği geçmedi. Model scikit-learn'ün varsayılan ağaç ayarlarıyla bırakıldı. Sınıf ağırlığı da sonucu değiştirmedi (0,849). Bu beklenen bir sonuç: AUC, sıralamaya dayalı bir ölçüt ve sınıf oranından etkilenmez.

**Ensemble denemesi:** HGB ile RF'nin olasılık ortalaması aynı 5 katmanda denendi.

| Model | CV AUC |
|---|---|
| HGB | 0,849 ± 0,034 |
| Rastgele Orman | 0,851 ± 0,039 |
| **Ensemble (ortalama)** | 0,852 ± 0,037 |

Ensemble HGB'den yalnızca 0,003 daha iyi. Bu kazanç eşiğin altında kaldı. Üstelik ensemble iki model taşımayı ve tahmin süresinin artmasını gerektiriyor. Bu yüzden **son model tek başına HGB** oldu.

## 5. Çapraz doğrulama stratejisi

CV yöntemini değiştirmedik (10° × 10° bloklar, `GroupKFold(5)`). Ama bu tercihin doğru olup olmadığını aynı modelle dört farklı bölme yöntemini karşılaştırarak test ettik:

![CV stratejisi ve değişken seçimi](cv_strateji_ve_degisken.png)

| Strateji | Blok sayısı | CV AUC |
|---|---|---|
| Rastgele 5 katman (mekânsal değil) | – | 0,922 ± 0,002 |
| Mekânsal blok 5° × 5° | 281 | 0,872 ± 0,025 |
| **Mekânsal blok 10° × 10° (kullanılan)** | **107** | **0,849 ± 0,034** |
| Mekânsal blok 20° × 20° | 50 | 0,789 ± 0,061 |

**Yorum:**
- **Rastgele bölme yanıltıcı derecede iyimser (0,922).** Birbirine birkaç kilometre uzaklıktaki noktalar hem eğitim hem doğrulama katmanına düşüyor. Model bunları "ezberleyerek" yüksek puan alıyor. Bloklar büyüdükçe başarı düşüyor. Bu, mekânsal otokorelasyonun gerçekten var olduğunu gösteriyor (Roberts vd., 2017).
- **10° bloklar dengeli bir seçim.** Türkiye testi, modelin hiç görmediği bir ülkeye aktarılmasını ölçüyor. 10° CV (0,849) bu testin (0,900) altında kalıyor, yani olduğundan iyi görünmüyor.
- **20° bloklar çok katı.** Bir katmanda Doğu Asya'nın tamamı gibi koca bir bölge eğitimden çıkıyor. Standart sapma iki katına çıkıyor (0,061). Ölçüm kararsızlaşıyor ve bu durum Türkiye senaryosunu temsil etmiyor.

Sonuç olarak 10° bloklar korundu. Raporlanan CV değeri, iyimser rastgele bölmeye göre 0,07 puan daha temkinli.

## 6. Değişken seçimi

Önceki aşamada, birbiriyle yüksek korelasyonlu değişkenleri atan 5 değişkenli bir set denenmişti. Bu set her ölçütte daha kötüydü (CV 0,841, Türkiye 0,884). Bu aşamada her değişkeni tek tek çıkardık (drop-one):

| Çıkarılan değişken | CV AUC farkı |
|---|---|
| BIO6 kış minimum sıcaklığı | −0,007 |
| BIO5 yaz maksimum sıcaklığı | −0,006 |
| BIO17 en kurak çeyrek yağışı | −0,004 |
| BIO15 yağış mevsimselliği | −0,003 |
| BIO1 yıllık ortalama sıcaklık | −0,001 |
| BIO10 en sıcak çeyrek sıcaklığı | −0,001 |
| BIO11 en soğuk çeyrek sıcaklığı | −0,001 |
| BIO12 yıllık yağış | +0,002 |

**Yorum:**
- Tek bir değişkenin çıkması en fazla 0,007 puan kaybettiriyor. Bunun sebebi değişkenler arasındaki yüksek korelasyon: biri çıkınca benzeri onun yerini dolduruyor. Örneğin BIO6 ile BIO11 arasındaki korelasyon 0,98.
- En büyük kaybı kış minimumu, yaz maksimumu ve kurak dönem yağışı yaratıyor. Bu, kokarcanın bilinen biyolojisiyle uyumlu: kışı canlı geçirebilmesi, yaz sıcağında gelişebilmesi ve kuraklığa karşı hassas olması belirleyici.
- **BIO12 (yıllık yağış)** çıkarılınca CV çok az artıyor (+0,002). Bu fark eşiğin altında. Ayrıca önceki aşamada BIO12'nin Türkiye testindeki permütasyon önemi de sıfırdı (−0,001). BIO12 bir sonraki sürümde çıkarılmaya aday. Ancak bu iyileştirme için değişken setini değiştirmedik: kazanç gürültü düzeyinde ve set değişirse gelecek projeksiyonlarının önceki sonuçlarla karşılaştırılması bozulur.

**Karar:** 8 değişkenli set korundu.

---

# Bölüm 2 – Test Teslimi (Test Submission)

## 1. Genel bakış

Bu aşamada sırasıyla şunlar yapıldı:

1. Son model (HGB, 0,03 / 200, varsayılan ağaç ayarları) eğitim verisinin tamamıyla yeniden eğitildi.
2. Model `kokarca_model.joblib` dosyasına kaydedildi.
3. Model, hiç görmediği Türkiye test setine uygulandı.
4. Aynı model, gelecek iklim senaryolarına ve 81 ilin her birine uygulandı.
5. İl tablosu ve harita verisi bir Streamlit uygulamasına bağlandı.

## 2. Test verisinin hazırlanması

| Bileşen | Kaynak | Not |
|---|---|---|
| Pozitif: 105 kokarca kaydı | GBIF, Türkiye, konum hatası ≤ 5 km, 5 km inceltme | Eğitimde hiç kullanılmadı |
| Negatif: 2.000 rastgele nokta | Türkiye il sınırları içinde, tohum sabit | Eğitimdeki arka plan noktalarıyla çakışmaz (Türkiye eğitimden çıkarıldı) |
| İklim değerleri | WorldClim 2.1, 10′ çözünürlük, 8 BIO değişkeni | Eğitimle aynı fonksiyon (`iklim8`) |

**Yapılan düzeltme:** Önceki aşamada rastgele noktalar 35,8–42,1° K ve 26–44,8° D arasındaki dikdörtgenden seçilmişti. Bu dikdörtgen Yunanistan, Bulgaristan, Gürcistan, Ermenistan, İran, Irak ve Suriye'nin bir kısmını da içeriyor. Kontrol edildiğinde **2.000 noktanın 384'ünün (%19) Türkiye dışında** olduğu görüldü.

Bu aşamada 81 ilin sınırları kullanıldı (geoBoundaries, ADM1). Rastgele noktalar sadece Türkiye sınırları içinden seçildi. Kıyıdaki ızgara kareleri için, merkezin 4 km çevresindeki noktalar da kontrol edildi.

Önceki tanımla yapılan test de, karşılaştırma için aynen tekrarlandı. Önceki aşamadaki sonuçlar birebir aynı çıktı (AUC 0,894). Bu da sonuçların tekrarlanabilir olduğunu gösteriyor.

## 3. Modelin uygulanması

```python
# Son model: tüm eğitim verisi (10.536 kokarca + 20.000 arka plan), Türkiye hariç
hgb = HistGradientBoostingClassifier(random_state=42, learning_rate=0.03, max_iter=200).fit(X, y)

# Eşik: eğitimdeki kokarca noktalarının %90'ını "uygun" sayan skor (10. persentil)
esik = float(np.percentile(hgb.predict_proba(dunya_k[hv])[:, 1], 10))      # = 0,379

# Kaydet: uygulama ve ileride yapılacak tahminler için
joblib.dump({"modeller": {"hgb": hgb}, "degiskenler": hv, "esik": esik}, "model/kokarca_model.joblib")

# Türkiye testi: 105 kayıt (y=1) + sınır içi 2.000 rastgele nokta (y=0)
t = pd.concat([tr_k.assign(y=1), yeni_neg.assign(y=0)])
t["skor"] = hgb.predict_proba(t[hv])[:, 1]
auc = roc_auc_score(t.y, t.skor)                                           # bootstrap 500 ile %95 GA

# Gelecek: 3 iklim modeli × 2 senaryo × 2 dönem; bir kare, 3 modelden en az 2'si "uygun" derse uygun
uyum = (np.array(tahminler) >= esik).sum(axis=0) >= 2
```

## 4. Test sonuçları

![Eğitim, CV ve test karşılaştırması](egitim_cv_test.png)

| Ölçüt | Eğitim (aynı veri) | Mekânsal CV | **Türkiye testi (ana)** | Türkiye testi (önceki tanım) |
|---|---|---|---|---|
| AUC | 0,935 | 0,849 ± 0,034 | **0,900 [0,875–0,922]** | 0,894 [0,871–0,916] |
| AUC, İstanbul hariç | – | – | 0,891 | 0,885 |
| Duyarlılık (eşik 0,379) | – | – | 0,81 (85/105) | 0,81 |
| Özgüllük | – | – | 0,838 (1.677/2.000) | 0,830 |
| TSS (duyarlılık + özgüllük − 1) | – | – | 0,648 | 0,639 |

**Yorum:**
- **Eğitim AUC'si (0,935) en yüksek değer, ama bir başarı ölçütü değil.** Model bu noktaları eğitim sırasında gördü. Eğitim ile CV arasındaki 0,09'luk fark, modelin bir miktar ezberleme yaptığını gösteriyor. Ağaç modellerinde bu normaldir. Asıl ölçüt bağımsız testtir.
- **Türkiye testi (0,900), mekânsal CV'den (0,849) yüksek çıktı.** Muhtemel açıklama: Türkiye'deki kayıtların çoğu, eğitim verisinde iyi temsil edilen Avrupa ve Kafkasya iklimlerine benzeyen Marmara-Karadeniz kıyısında. CV'deki bazı katmanlar ise eğitimde benzeri az olan bölgelere aktarım gerektiriyor.
- **Düzeltilmiş test, öncekinden biraz yüksek çıktı (0,900'e karşı 0,894).** Güven aralıkları neredeyse tamamen örtüşüyor, yani fark anlamlı değil. Önemli olan, sonucun artık doğru coğrafyaya, yani yalnızca Türkiye'ye dayanması.
- **İstanbul'daki kayıtlar çıkarılınca AUC 0,891.** 105 kaydın büyük bölümü İstanbul'da, ama başarı yalnızca bu yoğun kümeden kaynaklanmıyor.
- **TSS 0,648.** Tür dağılım modellerinde 0,6'nın üstü "iyi" kabul edilir (Allouche vd., 2006).

**Kaçırılan 20 kayıt:** İzmir 7, Ankara 6, Muğla 2, Balıkesir 2, Aydın 1, Nevşehir 1, Kırklareli 1. Bunların 12'si Ege ve Güney Marmara kıyısında (İzmir, Muğla, Balıkesir, Aydın), 7'si İç Anadolu'da (Ankara, Nevşehir), 1'i Trakya'da (Kırklareli). Bu bölgeler, kokarcanın dünyada yerleştiği iklimlere göre daha sıcak ve kurak (Ege) ya da daha karasal (İç Anadolu). Kayıtların bir kısmı kent içindeki yeni bulaşmalar olabilir: kentlerdeki sulanan alanlar ve ısı adası etkisi, yerel iklimi WorldClim'in 18 km'lik ortalamasından daha uygun hâle getirebilir. Bu nedenle model **"uygun değil" çıkan bir yeri "güvenli" ilan etmez**. Bu sınırlılık uygulamada da açıkça yazıyor.

**Ekstrapolasyon kontrolü:** Türkiye karelerinin ne kadarında en az bir iklim değişkeninin eğitimde görülen aralığın dışına çıktığı kontrol edildi:

| Dönem | Eğitim aralığı dışındaki kare |
|---|---|
| Bugün | %0 |
| 2021–2040 (SSP2-4.5 ve SSP5-8.5) | %0 |
| 2041–2060 SSP2-4.5 | %0,6 |
| 2041–2060 SSP5-8.5 | %1,1 |

Yani 2021–2040 projeksiyonlarında model, eğitimde görmediği bir iklimle karşılaşmıyor.

### İkinci bağımsız doğrulama: Bakanlık verisiyle il düzeyinde test

GBIF kayıtları dışında ikinci bir kaynakla da test yapıldı. Tarım ve Orman Bakanlığı, kokarcanın yoğun olduğu 13 ilde teyakkuza geçtiğini açıkladı: Artvin, Rize, Trabzon, Giresun, Ordu, Samsun, Sinop, Kastamonu, Bartın, Zonguldak, Karabük, Düzce ve Sakarya. Bu liste GBIF'ten tamamen bağımsız ve modelin hiçbir aşamasında kullanılmadı. Soru şu: Model bu 13 ili, diğer 68 ilden daha riskli görüyor mu?

![Bağımsız doğrulama ve samuray arısı tablosu](dogrulama_ve_samuray.png)

| Ölçüt | Sonuç |
|---|---|
| 13 yoğun ilden, modele göre bugün en az %50'si uygun olanlar | **12 / 13** (tek istisna Giresun, %46) |
| Diğer 68 ilden en az %50'si uygun olanlar | 10 / 68 |
| İl düzeyi AUC (13 yoğun il ve diğer 68 il) | **0,925** |
| Uygun alan medyanı | Yoğun 13 il: %96 · diğer iller: %0 |

Sonuç: Model, Bakanlığın sahadan bildirdiği yoğun bölgeyi bağımsız olarak büyük ölçüde doğru buluyor. Bu test, Bölüm 4'teki GBIF testinin tek bir veri kaynağına dayanma zayıflığını kapatıyor.

Modelin yüksek risk verdiği ama listede olmayan 10 il de var: İstanbul, Tekirdağ, Kocaeli, Yalova, Kırklareli, Edirne, Bolu, Bursa, Bilecik ve Amasya. Bunların çoğu Marmara'da, ve Bakanlık kaynakları da kokarcanın Marmara'da bulunduğunu belirtiyor. Yani bu iller "yanlış alarm" değil, büyük ihtimalle henüz yoğunluğu düşük olan uygun iller.

### Gelecek projeksiyonları (son model, yalnızca Türkiye kareleri)

![Bugün ve gelecek iklim uygunluğu](harita_final.png)

| Bölge | Bugün | 2021–40 SSP2-4.5 | 2021–40 SSP5-8.5 | 2041–60 SSP2-4.5 | 2041–60 SSP5-8.5 |
|---|---|---|---|---|---|
| **Türkiye (3.009 kare)** | **%15,6** | **%15,5** | **%15,6** | **%13,0** | **%11,5** |
| Marmara | 69 | 55 | 57 | 30 | 13 |
| Batı Karadeniz | 77 | 96 | 96 | 92 | 87 |
| Orta Karadeniz | 86 | 81 | 80 | 72 | 72 |
| Doğu Karadeniz | 45 | 54 | 57 | 59 | 55 |
| Ege | 2 | 0 | 0 | 0 | 0 |
| Akdeniz ve İç Anadolu | 0 | 0 | 0 | 0 | 0 |

Önceki aşamadaki sonuçlar, dikdörtgen ızgara üzerinde ve eski modelle hesaplanmıştı (bugün %16,0; 2041–2060'ta %12,5 ve %11,2). Yeni sonuçlar aynı tabloyu doğruluyor. **Uygun alanın toplam büyüklüğü 2040'a kadar neredeyse değişmiyor, ama yeri değişiyor.** Marmara ve Trakya ısınmayla uygunluk kaybediyor. Batı ve Doğu Karadeniz ise uygunluk kazanıyor.

### İl düzeyinde sonuçlar

Uygun alanı en az %50 olan il sayısı:

| Bugün | 2021–40 SSP2-4.5 | 2021–40 SSP5-8.5 | 2041–60 SSP2-4.5 | 2041–60 SSP5-8.5 |
|---|---|---|---|---|
| 22 | 20 | 20 | 19 | 15 |

| Riski en çok artan iller (2021–2040, SSP2-4.5) | Bugün → gelecek (%) | Riski en çok azalan iller | Bugün → gelecek (%) |
|---|---|---|---|
| Kastamonu | 55 → 92 | Edirne | 86 → 52 |
| Çankırı | 4 → 36 | Bursa | 59 → 32 |
| Bolu | 70 → 91 | Kırklareli | 96 → 75 |
| Trabzon | 70 → 85 | Bilecik | 59 → 41 |
| Ordu, Rize | 83 → 96, 56 → 69 | Amasya | 50 → 32 |
| Artvin | 54 → 64 | Kocaeli | 100 → 86 |

Bugün tamamen uygun olan iller (%100) şunlar: Bartın, Samsun, Sakarya, Yalova, Tekirdağ, Zonguldak, Kocaeli, Karabük, İstanbul ve Düzce. Bu liste, Türkiye'deki bilinen kayıtların yoğunlaştığı Marmara ve Batı Karadeniz kıyısıyla örtüşüyor. 44 ilde ise hiçbir senaryoda uygun kare çıkmıyor. Tablonun tamamı `uygulama/il_ozet.csv` dosyasında.

**Uygulamadaki anlamı:** Kastamonu, Bolu, Çankırı ve Doğu Karadeniz illeri, bugün kayıt az olsa bile **erken uyarı ağı için öncelikli aday**. Bu iller, samuray arısı salım planlamasında da dikkate alınmalı.

## 5. Modelin kullanıma sunulması (deployment)

1. **Model dosyası:** `kokarca_model.joblib` (726 KB). İçinde model, değişken listesi, eşik değeri ve scikit-learn sürümü kayıtlı. Yeni koordinatlar için `joblib.load(...)["modeller"]["hgb"].predict_proba(...)` ile tahmin alınabilir.
2. **Uygulama verisi:** Her ızgara karesinin skoru hesaplanıp kaydedildi: `izgara_final.csv` (3.009 kare × 5 senaryo), `il_ozet.csv` (81 il) ve `tur_iller.geojson` (il sınırları). Böylece uygulama açılırken model çalıştırmaya ve iklim dosyalarını yüklemeye gerek kalmıyor. Bu, ücretsiz Streamlit Community Cloud'un sınırlarına uyuyor.
3. **Streamlit uygulaması (`uygulama/app.py`):** Senaryo seçimi, il seçimi, harita, seçilen ilin bugün ve gelecek yüzdeleri, tüm iller tablosu ve "model ve sınırlılıklar" açıklaması içeriyor. Bir ilin uygun alanı bugün ya da 2021–2040'ta en az %50 ise uygulama "öncelikli izleme ili" uyarısı gösteriyor.
   - Yerel çalıştırma: `pip install -r requirements.txt` ve ardından `streamlit run app.py`
   - Yayın: GitHub deposu Streamlit Community Cloud'a bağlanacak (planlanan son tarih 8 Ocak).
4. **Entegrasyon:** Samuray arısı salım illeri uygulamaya ayrı bir katman olarak eklendi (Bölüm 5a). Bu bilgi modele girdi olarak verilmiyor.

## 5a. Samuray arısı katmanı (biyolojik mücadele önceliği)

Samuray arısı (*Trissolcus japonicus*), kokarcanın yumurtalarını parazitleyen doğal düşmanı. Bakanlık 2025'te 40 ilde yaklaşık 1.156.000 arı salımı yaptı, ama il listesini yayımlamıyor.

**Neden ayrı bir model kurulmadı?** GBIF'te inceltmeden sonra yalnızca 53 bağımsız samuray arısı kaydı kalıyor ve hiçbiri Türkiye'den değil (bkz. Literatür ve Veri İncelemesi). Bu veriyle güvenilir bir model kurulamaz.

**Neden salım bilgisi kokarca modeline girdi olarak verilmedi?** Salımlar zaten kokarcanın bulunduğu illere yapılıyor. Bu bilgi modele girerse, model kokarcanın yerini iklimden değil salım listesinden "öğrenir". Bu bir veri sızıntısı olur.

**Yapılan:** İl tarım müdürlükleri ve araştırma enstitülerinin 2024–2026 haberleri tek tek tarandı. Salım yapıldığı kaynakla doğrulanabilen **21 il** belirlendi (dosya: `uygulama/samuray_salim.csv`, her il için kaynak bağlantısı içinde): Artvin, Rize, Trabzon, Giresun, Gümüşhane, Ordu, Samsun, Sinop, Amasya, Kastamonu, Bartın, Zonguldak, Karabük, Düzce, Sakarya, Yalova, Bursa, Edirne, Ankara, Eskişehir ve Isparta. Bu iller, modelin 2021–2040 (SSP2-4.5) risk sonucuyla çapraz tabloya kondu:

| | Salım haberi var (21 il) | Salım haberi bulunamadı (60 il) |
|---|---|---|
| **2021–40'ta uygun alan ≥ %50 (20 il)** | **15 · Salıma devam**: Bartın, Samsun, Sakarya, Zonguldak, Karabük, Düzce, Yalova, Sinop, Ordu, Trabzon, Rize, Kastamonu, Artvin, Giresun, Edirne | **5 · Öncelikli aday**: İstanbul, Tekirdağ, Kocaeli, Kırklareli, Bolu |
| **2021–40'ta uygun alan < %50 (61 il)** | **6 · İzle / kaynak kaydırılabilir**: Bursa, Amasya, Gümüşhane, Ankara, Eskişehir, Isparta | 55 · Şimdilik gerek yok |

**Yorum:**
- **Uyum yüksek.** Gelecekte riskli olan 20 ilin 15'inde salım zaten yapılıyor. Bakanlığın sahadaki önceliği ile modelin iklim temelli önceliği büyük ölçüde örtüşüyor.
- **Öncelikli adaylar** (İstanbul, Tekirdağ, Kocaeli, Kırklareli, Bolu): İklim 2040'a kadar uygun kalıyor (Bolu'da %70'ten %91'e çıkıyor), ama bu illerde salım haberi bulunamadı. Not: "Haber bulunamadı", salım yapılmadığı anlamına gelmiyor. Bakanlık 40 il diyor, biz 21'ini doğrulayabildik. Bu iller, Bakanlıkla kontrol edilecek ilk liste olarak sunuluyor.
- **Riski artan ve salım yapılan iller** (Kastamonu %55'ten %92'ye, Ordu, Trabzon, Rize, Artvin, Giresun, Sinop): Salımın sürdürülmesi ve arının bu illerde kalıcı olarak yerleşip yerleşmediğinin izlenmesi önerilir.
- **İklim uygunluğu düşük ama salım yapılan iller** (Ankara, Eskişehir, Isparta, Gümüşhane, Amasya, Bursa): Burada iki olasılık var. Ya kaynaklar daha riskli illere kaydırılabilir, ya da model bu illeri hafife alıyor. Ankara'da kaçırılan 6 kayıt (Bölüm 4), ikinci olasılığı ciddiye almayı gerektiriyor. Bu yüzden öneri "izlemeye devam" olarak bırakıldı, "salımı durdurun" denmedi.

**Uygulamadaki karşılığı:** Haritada salım yapılan iller yeşil çerçeveyle gösteriliyor. Bir il seçildiğinde, o ilin dört gruptan hangisine girdiği ve salım haberinin kaynağı görünüyor.

**Gelecek çalışma:** Bakanlığın arının kalıcı olarak yerleştiği illere dair izleme verisi açılırsa, aynı yöntemle samuray arısı için de bir iklim modeli kurulabilir. Böylece "kokarcanın yayılacağı ama arının tutunamayacağı" bölgeler, yani biyolojik mücadele açığı, haritalanabilir.

## 6. Kod

Kodun tamamı `3_model_iyilestirme_ve_test.ipynb` defterinde. Temel bölümler:

**Mekânsal bloklar ve CV:**
```python
def bloklar(derece):
    # derece x derece karelere böl; aynı karedeki noktalar aynı katmanda kalır
    return (np.floor(latlon.lat / derece) * 1000 + np.floor(latlon.lon / derece)).astype(int).values

def cv_auc(model, Xs=None, grup=None, bolucu=None):
    sk = cross_val_score(model, X if Xs is None else Xs, y, groups=grup10 if grup is None else grup,
                         cv=GroupKFold(5) if bolucu is None else bolucu, scoring="roc_auc")
    return round(sk.mean(), 3), round(sk.std(), 3)
```

**İnce ayar ve seçim kuralı:**
```python
izgara = [{"max_leaf_nodes": a, "min_samples_leaf": b, "l2_regularization": c}
          for a, b, c in itertools.product([15, 31, 63], [20, 100], [0.0, 1.0])]
ince = [{"ayar": p, "cv_auc": cv_auc(hgb_kur(**p))[0]} for p in izgara]
en = max(ince, key=lambda r: r["cv_auc"])
hgb_ek = en["ayar"] if en["cv_auc"] - temel_cv >= 0.005 else {}   # küçük kazanç = varsayılanı koru
```

**Ensemble (aynı katmanlarda, sızıntısız):**
```python
for egt, dog in cv.split(X, y, grup10):
    ph = hgb_kur().fit(X.iloc[egt], y[egt]).predict_proba(X.iloc[dog])[:, 1]
    pr = rf_kur().fit(X.iloc[egt], y[egt]).predict_proba(X.iloc[dog])[:, 1]
    kat["Ensemble"].append(roc_auc_score(y[dog], (ph + pr) / 2))
```

**Nokta → il eşleştirmesi (ek kütüphane gerektirmez, `matplotlib.path`):**
```python
def il_bul(df):
    # Kıyı kareleri için merkez + 4 km kaydırılmış noktalar da denenir
    for dx, dy in [(0, 0), (0.04, 0), (-0.04, 0), (0, 0.04), (0, -0.04)]:
        ...
        for ad, yollar in iller:
            ic = np.any([yol.contains_points(pts) for yol in yollar], axis=0)
```

---

# Sonuç

**Elde edilenler:**
- **İyileştirme:** Bu veride ince ayar ve ensemble sonucu anlamlı ölçüde değiştirmedi. Bütün denemeler 0,846–0,852 aralığında kaldı. Bu "başarısız" bir deneme değil, önemli bir bulgu: model ayarlara duyarlı değil, kararlı. Sonucu belirleyen, verinin coğrafi kapsamı ve doğru doğrulama yöntemi. Bu yüzden daha basit olan tek HGB modeli tercih edildi.
- **Doğrulama:** Rastgele bölmenin başarıyı 0,07 puan abarttığı sayısal olarak gösterildi. Mekânsal blok seçimi de böylece gerekçelendirildi.
- **Test:** Hata bulundu ve düzeltildi. Rastgele test noktalarının %19'u Türkiye dışındaydı. Düzeltilmiş bağımsız testte AUC 0,900 [0,875–0,922], duyarlılık 0,81, özgüllük 0,84, TSS 0,65. GBIF'ten bağımsız ikinci testte, Bakanlığın yoğun 13 ilinin 12'si modelde de riskli çıktı (il düzeyi AUC 0,925).
- **Samuray arısı:** Haberlerden doğrulanan 21 salım ili, modelin gelecek riskiyle karşılaştırıldı. Riskli 20 ilin 15'inde salım var. 5 il (İstanbul, Tekirdağ, Kocaeli, Kırklareli, Bolu) öncelikli aday olarak belirlendi.
- **Çıktı:** 81 il için bugün ve dört gelecek senaryosu hesaplandı. Model kaydedildi ve Streamlit uygulamasının ilk sürümü hazırlandı.

**Karşılaşılan zorluklar:**
1. Ayar denemeleri arasındaki farklar katmanlar arası değişkenliğin altında kaldı. Karar vermek için önceden belirlenmiş bir eşik kuralı (0,005) kullanıldı.
2. Ege ve İç Anadolu'daki 20 kayıt kaçırıldı. Model, sıcak-kurak bölgelerdeki ve kentlerdeki bulaşmaları yakalamakta zorlanıyor.
3. Uzak gelecekte (2041–2060) bazı karelerde iklim, eğitim aralığının dışına çıkıyor (%0,6–1,1). Bu sonuçlar ek bilgi olarak, ihtiyatla sunuldu.

**Sıradaki adımlar (final, 15 Ocak):** Uygulamayı Streamlit Cloud'da yayınlamak, salım il listesini Bakanlıktan resmî olarak teyit etmek ve final raporunda il önceliklendirmesini literatürle karşılaştırmak.

# Kaynaklar

**Veri**
- GBIF.org – *Halyomorpha halys* kayıtları. https://www.gbif.org
- Fick, S. E. ve Hijmans, R. J. (2017). WorldClim 2: new 1-km spatial resolution climate surfaces for global land areas. *International Journal of Climatology*, 37(12), 4302–4315.
- WorldClim CMIP6 iklim projeksiyonları (ACCESS-CM2, MPI-ESM1-2-HR, IPSL-CM6A-LR; SSP2-4.5, SSP5-8.5). https://www.worldclim.org
- Runfola, D. vd. (2020). geoBoundaries: A global database of political administrative boundaries. *PLoS ONE*, 15(4), e0231866.

**Bakanlık ve kurum kaynakları**
- Tarım ve Orman Bakanlığı – Kahverengi Kokarca Eylem Planı (2023–2025) ve "207 bin samuray arısı salımı" haberi. https://www.tarimorman.gov.tr
- Yoğun 13 il listesi: Sözcü, "Önlemler yetersiz kaldı, giderek yayılıyor: 13 il diken üstünde" (Bakanlık açıklamasına dayanarak).
- İl düzeyi salım kaynakları: `uygulama/samuray_salim.csv` dosyasında her il için bağlantı.

**Yöntem**
- Roberts, D. R. vd. (2017). Cross-validation strategies for data with temporal, spatial, hierarchical, or phylogenetic structure. *Ecography*, 40(8), 913–929. doi:10.1111/ecog.02881
- Allouche, O., Tsoar, A. ve Kadmon, R. (2006). Assessing the accuracy of species distribution models: prevalence, kappa and the true skill statistic (TSS). *Journal of Applied Ecology*, 43(6), 1223–1232.

**Kütüphaneler**
- scikit-learn (HistGradientBoostingClassifier, RandomForestClassifier, GroupKFold), pandas, NumPy, rasterio, matplotlib, joblib, Streamlit
