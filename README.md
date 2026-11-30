# Kahverengi Kokarca İklim Uygunluk Haritası – Literatür, Veri ve Teknoloji İncelemesi

Samsung Innovation Campus – Yapay Zekâ Capstone Projesi · Kasım 2026

## İçindekiler

1. [Literatür incelemesi](#bölüm-1-literatür-incelemesi)
2. [Veri araştırması](#bölüm-2-veri-araştırması)
3. [Teknoloji incelemesi](#bölüm-3-teknoloji-incelemesi)
4. [Samuray arısı ve biyolojik mücadele](#bölüm-4-samuray-arısı-ve-biyolojik-mücadele)
5. [Kaynakça](#kaynakça)

## Bölüm 1: Literatür incelemesi

### 1.1 Giriş

Kahverengi kokarca (*Halyomorpha halys*), 300'den fazla konukçu bitkisi olan, Doğu Asya kökenli istilacı bir böcektir. Türkiye'de ilk kez 2017'de görüldü. Bugün Karadeniz ve Marmara'da tarım ürünlerine zarar veriyor ve Adana gibi yeni illere ulaştı.

Araştırma sorumuz şu: **Türkiye'nin hangi bölgeleri bugün kokarca için iklim açısından uygun, ve bu tablo önümüzdeki on yıllarda nasıl değişecek?** Bu soru önemli, çünkü Tarım ve Orman Bakanlığı'nın tuzak, ilaçlama ve samuray arısı gibi kaynakları sınırlı. Riskin nerede olduğunu önceden bilmek, bu kaynakları doğru yere yönlendirmeyi sağlar.

Literatürü incelemek iki nedenle gerekli. Birincisi, kokarcanın iklimle ilişkisini başka ülkelerde kimlerin, hangi yöntemle modellediğini bilmeden yöntem seçemeyiz. İkincisi, Türkiye için böyle bir modelin zaten yapılıp yapılmadığını görmemiz gerekiyor.

### 1.2 Düzen

Çalışmaları üç temada topladık:

1. **Türün yayılışı ve Türkiye'deki durum:** Kokarca nerede, ne kadar hızlı yayılıyor?
2. **Süreç temelli (mekanistik) iklim modelleri:** Böceğin biyolojisinden yola çıkan CLIMEX modelleri.
3. **Korelatif ve makine öğrenmesi modelleri:** Gözlem kayıtlarından iklim ilişkisini öğrenen modeller (MaxEnt, ağaç tabanlı yöntemler).

### 1.3 Tema 1: Türün yayılışı ve Türkiye'deki durum

**Ak vd. (2019)** Türkiye'de kokarca üzerine yapılan ilk kapsamlı çalışmadır. Karadeniz Bölgesi'nde türün yayılışını, yoğunluğunu, popülasyon değişimini ve konukçularını saha çalışmasıyla belirler. *Katkısı:* Sorunun Türkiye'deki boyutunu ortaya koyar.

**Kalkan ve Satar (2023)** kokarcayı Doğu Akdeniz'de, Adana'da ilk kez kaydetti. Yöntem saha taramasıdır. Popülasyon henüz düşüktür, ancak yazarlar Adana ikliminin türün üremesine uygun olabileceğini ve turunçgil, mısır, soya için risk oluşturduğunu belirtir. *Katkısı:* Türün Karadeniz dışına da yayıldığını gösterir. Ancak bu uygunluk iddiası bir modele değil, uzman yorumuna dayanır.

### 1.4 Tema 2: Süreç temelli iklim modelleri (CLIMEX)

**Kriticos vd. (2017)** kokarcanın dünya genelindeki potansiyel dağılımını CLIMEX ile modelledi. CLIMEX, böceğin sıcaklık ve nem gereksinimlerinden yola çıkan bir biyoiklim modelidir. Model ABD'deki geniş bağımsız kayıtlarla ve Avrupa'daki daha sınırlı verilerle doğrulandı ve güvenilir kayıtların tamamıyla uyumlu çıktı. *Katkısı:* Türün iklimle sınırlandığını küresel ölçekte gösterir. Türkiye'yi ayrıca ele almaz.

**Kistner (2017, USDA)** CLIMEX ile bugünkü ve gelecekteki iklimde Kuzey Amerika ve Avrupa için uygun alanları karşılaştırdı. Tek bir salım senaryosu (A2) ve iki iklim modeli kullandı. *Katkısı:* İklim değişikliğinin uygun alanı kaydırabileceğini gösterir. Kullandığı senaryolar bugünkü CMIP6 senaryolarından eskidir.

**Stoeckli vd. (2020)** İsviçre için yaklaşık 2 km çözünürlüklü iklim verisiyle CLIMEX modeli kurdu ve 2004–2019 vatandaş bilimi kayıtlarıyla doğruladı. Türün İsviçre'deki uygun alanların neredeyse tamamına yerleştiğini buldu. İklim senaryolarında yayılışın daha yükseklere çıkacağını ve yılda bir yerine iki nesil vermenin yaygınlaşacağını öngördü. *Katkısı:* Yüksek çözünürlüğün ve vatandaş bilimi verisinin değerini gösterir. Bizim projemiz de aynı tür veriyi (iNaturalist üzerinden GBIF) kullanıyor.

### 1.5 Tema 3: Korelatif ve makine öğrenmesi modelleri

**Zhu vd. (2012)** kokarcanın potansiyel dağılımını iki korelatif yöntemle (MaxEnt ve GARP) tahmin etti. Anavatandaki kayıtlarla eğitilen modeli istila edilen bölgelere uyguladı. Az sayıda iklim değişkeni kullanmanın, modelin yeni bölgelere aktarılabilirliğini artırdığını buldu. *Katkısı:* "Bir bölgede öğren, başka bölgede sına" fikrinin kokarca için işe yaradığını gösterir. Bizim de 8 değişkenle sınırlı kalmamızın gerekçesidir.

**Valavi vd. (2022)** sadece varlık kaydı (presence-only) olan tür dağılım modellerini 225 tür ve altı bölge üzerinde karşılaştırdı. MaxEnt, GAM, rastgele orman, XGBoost ve benzeri yöntemleri aynı arka plan nokta mantığıyla test etti. *Katkısı:* En iyi sonuçları topluluk (ensemble) modelleri ve dengesiz veriye göre ayarlanmış rastgele orman verdi. Çalışma, ağaç tabanlı makine öğrenmesi yöntemlerinin bu alanda güçlü olduğunu ve modellerin bağımsız veriyle değerlendirilmesi gerektiğini gösterir. Türkiye'yi test için ayırmamızın dayanağıdır; ayarlanmış rastgele ormanı ikinci bir model olarak denememiz gerektiğini de düşündürür.

**Arslan vd. (2021)** ve **Farooq (2025)** Türkiye'de başka türler (kokulu ardıç ve *Bidens frondosa*) için makine öğrenmesi ve MaxEnt ile habitat uygunluk haritaları üretti. *Katkıları:* Bu yöntemlerin Türkiye ölçeğinde uygulanabildiğini gösterir. Kokarca için böyle bir çalışma yoktur.

### 1.6 Karşılaştırma

| Çalışma | Bölge | Yöntem | Gelecek iklim | Türkiye |
| --- | --- | --- | --- | --- |
| Ak vd. 2019 | Türkiye (Karadeniz) | Saha gözlemi | Yok | Var, model yok |
| Kalkan ve Satar 2023 | Türkiye (Adana) | Saha taraması | Yok | Var, model yok |
| Kriticos vd. 2017 | Dünya | CLIMEX (mekanistik) | Yok | Ayrıca ele alınmıyor |
| Kistner 2017 | K. Amerika, Avrupa | CLIMEX | A2 senaryosu, 2 model | Yok |
| Stoeckli vd. 2020 | İsviçre | CLIMEX, 2 km | Var | Yok |
| Zhu vd. 2012 | Dünya | MaxEnt, GARP | Yok | Ayrıca ele alınmıyor |
| Valavi vd. 2022 | 6 bölge, 225 tür | Çoklu ML karşılaştırması | Yok | Yok |
| Arslan vd. 2021, Farooq 2025 | Türkiye | ML, MaxEnt | Var (SSP2-4.5, SSP5-8.5) | Var, başka türler |

**Ortak noktalar:** Tüm modelleme çalışmaları kokarcanın yayılışının büyük ölçüde iklimle (özellikle sıcaklıkla) sınırlandığında birleşiyor. Hepsi modeli bağımsız gözlemlerle doğrulamayı şart koşuyor.

**Farklar:** CLIMEX çalışmaları böceğin biyolojisinden yola çıkıyor ve laboratuvar verisine ihtiyaç duyuyor. Korelatif modeller ise kayıtlardan öğreniyor ve yeni veriyle kolayca güncellenebiliyor, ancak örnekleme yanlılığına daha açık. Türkiye çalışmaları yayılışı belgeliyor ama tahmin yapmıyor.

### 1.7 Sonuç

Literatürden üç ders çıkıyor. Kokarcanın yayılışı iklimle belirleniyor, bu yüzden iklim temelli bir harita anlamlı. Az sayıda değişkenle eğitilen ve bağımsız bölgede sınanan modeller güvenilir sonuç veriyor. Ağaç tabanlı makine öğrenmesi yöntemleri bu iş için güçlü seçenekler.

**Boşluk:** Türkiye için kokarcaya özel, makine öğrenmesiyle kurulmuş, Türkiye kayıtlarıyla bağımsız olarak sınanmış ve CMIP6 iklim senaryolarıyla geleceğe taşınmış bir uygunluk modeli bulamadık.

**Projemizin katkısı:** Dünya kayıtlarıyla eğitilen bir modeli Türkiye'de sınayacak, basit kural tabanlı yöntemlerle karşılaştıracak ve bugünkü ile gelecekteki risk haritasını il ve bölge düzeyinde üreteceğiz. Bu harita, Bakanlığın ve yerel çiftçilerin izleme ve mücadele kaynaklarını önceliklendirmesine yardımcı olabilir.

## Bölüm 2: Veri araştırması

### 2.1 Giriş

Projemiz şu soruyu yanıtlamayı hedefliyor: Kahverengi kokarca için Türkiye'nin hangi bölgeleri bugün ve gelecekte iklim açısından uygun? Bu soruyu yanıtlamak için iki tür veriye ihtiyaç var: böceğin görüldüğü yerler ve bu yerlerin iklimi.

Veriyi ayrıntılı incelemek gerekli, çünkü kayıtların çoğu vatandaş gözlemi. Bu kayıtlar böceğin nerede yaşadığını olduğu kadar insanların nerede fotoğraf çektiğini de yansıtıyor. Bu yanlılığı bilmeden kurulan bir model yanıltıcı olur.

### 2.2 Düzen

Veriyi projedeki rolüne göre dört grupta inceliyoruz: (1) eğitim için dünya kayıtları, (2) test için Türkiye kayıtları, (3) bugünkü iklim, (4) gelecek iklim projeksiyonları. Ardından her grubun bulgularını ve ilk analiz sonuçlarını veriyoruz.

### 2.3 Veri tanımı

| Veri | Kaynak | Format | Boyut (temizlik sonrası) | Rolü |
| --- | --- | --- | --- | --- |
| Kokarca kayıtları, dünya | [GBIF](https://www.gbif.org) (Küresel Biyoçeşitlilik Bilgi Altyapısı), API | JSON → tablo (enlem, boylam, ülke, tarih, konum hatası) | 77 ülke, 10.536 nokta; 1.774'ü anavatandan | Eğitim (1 sınıfı) |
| Kokarca kayıtları, Türkiye | GBIF, API | Aynı tablo | 337 ham kayıt → 105 bağımsız nokta | Bağımsız test |
| Bugünkü iklim | [WorldClim 2.1](https://www.worldclim.org), 1970–2000 ortalaması | GeoTIFF raster, ~18 km (10 yay dakikası) | 8 biyoiklim değişkeni (BIO1, 5, 6, 10, 11, 12, 15, 17; ayrıntı 2.4'te) | Model girdisi |
| Gelecek iklim | WorldClim CMIP6 projeksiyonları | GeoTIFF raster, ~18 km | 3 iklim modeli (ACCESS-CM2, MPI-ESM1-2-HR, IPSL-CM6A-LR) × 2 senaryo (SSP2-4.5, SSP5-8.5) × 2 dönem (2021–2040, 2041–2060) | Projeksiyon girdisi |
| Arka plan noktaları | Kendi üretimimiz | Tablo | Kayıtlara en fazla 300 km uzaklıkta 20.000 rastgele kara noktası (Türkiye hariç) | Eğitim (0 sınıfı) |
| Türkiye test noktaları | Kendi üretimimiz | Tablo | 2.000 rastgele kara noktası | Test (0 sınıfı) |

**Neden bu veriler?** GBIF, kokarca kayıtlarını dünya çapında tek yerde toplayan, açık ve ücretsiz tek kaynak. WorldClim, tür dağılım modellemesinde standart iklim verisi ve aynı değişkenleri gelecek senaryoları için de sunuyor. Bu sayede bugün eğitilen model hiçbir dönüşüm yapmadan geleceğe uygulanabiliyor.

**Temizlik adımları:**

1. Konum hatası 5 km'den büyük kayıtlar elendi (Türkiye'de 44 kayıt).
2. Mekansal inceltme: Aynı 5 km'lik karede birden fazla kayıt varsa tek sayıldı. Böylece popüler bir parkın 50 fotoğrafı modeli tek başına yönlendirmiyor.
3. Ülke başına en fazla 1.500 kayıt alındı.
4. Türkiye eğitimden tamamen çıkarıldı. Model Türkiye'yi ilk kez testte görüyor.

### 2.4 Bulgular ve içgörüler

**Dünya kayıtları.** Ham kayıtların büyük kısmı Almanya, Belçika ve Hollanda'dan geliyordu. Ülke başına sınır olmasaydı model kokarcanın değil, "Belçika ikliminin" profilini öğrenirdi. Sınırdan sonra anavatandan (Japonya, Çin, Kore, Tayvan) 1.774 kayıt eğitimde yer aldı. Bu, türün sıcak ve nemli Asya iklimlerini de öğrenmeyi sağlıyor.

**Türkiye kayıtları.** Ham kayıtların yaklaşık %47'si İstanbul'dan, %96'sı vatandaş gözlemi (iNaturalist). İnceltmeden sonra İstanbul'un payı %32'ye (105 noktanın 34'ü) iniyor. 337 ham kayıt temizlik ve inceltmeden sonra 105 bağımsız noktaya indi. 105 nokta, AUC için yaklaşık ±0,05'lik bir güven aralığı veriyor. Bu, modeli baseline'larla karşılaştırmak için yeterli.

**İklim verisi.** Gelecek iklim dosyalarında Türkiye'nin 335 kıyı karesi (karelerin yaklaşık %9'u) boş geliyordu. Model bu boş değerleri yüksek riske yönlendirdiği için ilk sonuç "uygun alan artıyor" (%18,8) şeklindeydi. Boş kareleri en yakın komşu karenin iklimiyle doldurduktan sonra sonuç tersine döndü: Uygun alan daralıyor (%12,5). Bu, veri kontrolünün sonucu doğrudan değiştirebildiğini gösteriyor.

### Betimsel analiz

**Eğitim verisinin ülke dağılımı.** Ülke başına sınır ve inceltmeden sonra eğitim verisi 73 ülkeden 10.536 noktadan oluşuyor. En büyük üç ülkenin (ABD, Fransa, İtalya) payı %25,7. Anavatandan Japonya 555, Çin 495, Güney Kore 488 ve Tayvan 236 noktayla temsil ediliyor.

![Eğitim verisinde ilk 15 ülke](gorseller/ulke_dagilimi.png)

*Kaynak: GBIF, Kasım 2026 · kokarca/dunya_iklim.csv · Kahverengi Kokarca Colab defteri, hücre 2*

**Türkiye test noktaları.** 105 bağımsız noktanın illere dağılımı: İstanbul 34, Sakarya 10, Kocaeli 8, İzmir 7, Samsun 6, Ankara 6, Trabzon 5, Ordu 4, Bartın 3, Yalova 3; kalan 19 nokta diğer illerde. Noktaların büyük kısmı son üç yıla ait. Bu, hem türün yayılmasını hem de vatandaş gözleminin artmasını yansıtabilir; veri ikisini ayırt etmiyor.

![Türkiye test noktalarının yıllara göre dağılımı](gorseller/turkiye_yil.png)

*Kaynak: GBIF · kokarca/turkiye_test_iklim.csv · her 5 km karede tutulan kaydın yılı*

**İklim değişkenleri.** Modele giren 8 değişkenin medyanı ve parantez içinde alt ve üst çeyrekleri (WorldClim 2.1, 1970–2000):

| Değişken | Birim | Kokarca (eğitim, n=10.536) | Arka plan (n=20.000) | Türkiye testi (n=105) |
| --- | --- | --- | --- | --- |
| BIO1 Yıllık ortalama sıcaklık | °C | 10,6 (9,4–13,0) | 9,9 (6,1–15,6) | 13,8 (12,7–14,2) |
| BIO5 En sıcak ayın en yüksek sıcaklığı | °C | 26,3 (23,8–28,6) | 27,8 (22,9–31,5) | 27,4 (25,9–28,5) |
| BIO6 En soğuk ayın en düşük sıcaklığı | °C | −2,0 (−4,9 ile 0,6) | −4,9 (−11,2 ile 1,7) | 2,3 (0,6–2,8) |
| BIO10 En sıcak çeyreğin ortalaması | °C | 19,8 (17,6–22,4) | 20,5 (16,3–24,6) | 21,7 (20,7–22,5) |
| BIO11 En soğuk çeyreğin ortalaması | °C | 2,2 (−0,3 ile 4,8) | 0,1 (−5,5 ile 7,1) | 6,2 (5,1–6,4) |
| BIO12 Yıllık yağış | mm | 848 (665–1.205) | 691 (492–1.096) | 738 (692–766) |
| BIO15 Yağış mevsimselliği | % (değişim katsayısı) | 26,4 (17,4–42,2) | 38,8 (25,2–67,1) | 41,9 (29,0–46,3) |
| BIO17 En kurak çeyreğin yağışı | mm | 147 (98–184) | 88 (34–149) | 94 (84–128) |

Tablodan iki içgörü çıkıyor:

- **Kokarca, çok soğuk kışlardan ve kurak yazlardan uzak duruyor.** Kokarca noktalarında en soğuk ayın alt çeyreği −4,9 °C, arka planda −11,2 °C. En kurak çeyreğin yağışı kokarcada 147 mm, arka planda 88 mm. Yağış da yıla daha düzenli dağılmış (BIO15: 26 ve 39). Bu farklar, modelin iklimden öğrenebileceği bir sinyal olduğunu gösteriyor.
- **Türkiye kayıtları, eğitim verisinin sıcak ve kuru ucunda.** Türkiye noktalarının kışı tipik eğitim noktasından daha ılık (BIO11: 6,2 ve 2,2 °C), kurak mevsimi daha kuru (BIO17: 94 ve 147 mm). Bu durum, modelin Ege gibi sıcak ve kuru bölgelerdeki gerçek kayıtları düşük tahmin etmesiyle tutarlı.

Aynı grafiklerin Python sürümleri (ülke dağılımı, dünya haritası, 8 değişkenin kutu grafikleri) Google Drive'da `kokarca/eda` klasöründe.

**İlk model sonuçları (Türkiye testi, 105 kokarca + 2.000 rastgele nokta):**

| Yöntem | AUC (%95 aralık) |
| --- | --- |
| Mesafe kuralı (baseline 1) | 0,693 (0,656–0,728) |
| İklim zarfı, Bioclim (baseline 2) | 0,803 (0,762–0,840) |
| HistGradientBoosting (modelimiz) | 0,904 (0,885–0,923) |

Model en güçlü baseline'ı 0,10 AUC farkla geçiyor (%95 aralık +0,07 ile +0,13). İstanbul kayıtları çıkarıldığında AUC 0,900, rastgele noktalar kokarca kayıtlarına 150 km içinden seçildiğinde 0,823 oluyor. Her iki zor testte de model farklılığını koruyor.

**Bölgesel tablo.** Bugün Türkiye'deki kara karelerinin %16,0'sı uygun. Ana sonucumuz olan yakın dönemde (2021–2040) toplam uygun alan neredeyse aynı kalıyor (SSP2-4.5'te %15,5, SSP5-8.5'te %15,4), ama dağılımı şimdiden değişiyor. 2041–2060'ta ise toplam alan da daralıyor (%12,5 ve %11,2). Yani risk önce yer değiştiriyor, sonra küçülüyor: Marmara'dan Karadeniz'e kayıyor.

![Bölgelere göre iklim uygunluğu: bugün, 2021–2040 ve 2041–2060](gorseller/bolge_uygunluk.png)

*Kaynak: Kahverengi Kokarca Colab defteri, hücre 3 · WorldClim 2.1 ve CMIP6 (3 model) · ~18 km ızgara · SSP2-4.5*

Batı Karadeniz 2021–2040'ta %93'le zirveye çıkıyor, Doğu Karadeniz %45'ten %56'ya yükseliyor. Marmara'daki düşüş yakın dönemde sınırlı (%65'ten %57'ye), 2041–2060'ta belirginleşiyor (%30). Tüm senaryolar aşağıdaki tabloda:

| Bölge | Bugün | 2021–2040 SSP2-4.5 | 2021–2040 SSP5-8.5 | 2041–2060 SSP2-4.5 | 2041–2060 SSP5-8.5 |
| --- | --- | --- | --- | --- | --- |
| Marmara | %65 | %57 | %55 | %30 | %15 |
| Batı Karadeniz | %75 | %93 | %93 | %87 | %85 |
| Orta Karadeniz | %78 | %81 | %81 | %75 | %72 |
| Doğu Karadeniz | %45 | %56 | %56 | %57 | %50 |
| Ege | %12 | %0 | %2 | %0 | %0 |
| Akdeniz | %0 | %0 | %0 | %0 | %0 |
| İç Anadolu | %0 | %0 | %0 | %0 | %0 |
| **Türkiye geneli** | **%16,0** | **%15,5** | **%15,4** | **%12,5** | **%11,2** |

*Bölgedeki kara karelerinin yüzdesi; gelecekte 3 iklim modelinden en az 2'si uygun buluyor. Kahverengi Kokarca Colab defteri, hücre 3.*

Marmara ve Ege'deki düşüşe düşük güven veriyoruz. Model sıcak ve kuru bölgelerde bugünkü gerçek kayıtları bile düşük tahmin ediyor: Ege'deki 12 gerçek kayıttan yalnızca 1'i eşiği geçiyor.

### 2.5 Sonuç

Veri araştırmasının üç ana bulgusu var. Birincisi, veri projeye yeterli: 10.536 eğitim ve 105 bağımsız test noktası var. İkincisi, verinin yanlılıkları (Avrupa ağırlığı, İstanbul ağırlığı, eksik kıyı kareleri) bulundu ve düzeltildi ya da ayrı testlerle kontrol edildi. Üçüncüsü, ilk sonuçlar iklimin kokarca riskini açıkladığını ve makine öğrenmesinin basit kurallardan daha iyi çalıştığını gösteriyor.

Projenin hedefi açısından en önemli içgörü, riskin yer değiştirmesi. Batı ve Doğu Karadeniz'de uygunluk artıyor. Bu, izleme kaynaklarının gelecekte nereye kaydırılması gerektiğine dair somut bir sinyal.

**Bilinen sınır:** Kokarca hâlâ yayılıyor ve dağılımı iklimle dengeye ulaşmadı. Bu yüzden "kayıt yok" her zaman "böcek yok" anlamına gelmiyor.

**Dönem seçimi:** Ana sonuç olarak yakın dönemi (2021–2040) kullanıyoruz, çünkü Bakanlığın planlama ufkuna daha yakın ve belirsizliği daha düşük. 2041–2060 dönemi, kaymanın zamanla nasıl büyüdüğünü göstermek için ek bilgi olarak veriliyor. İki dönem aynı modelle hesaplandı; 2041–2060 sonuçları ilk çalıştırmayla birebir aynı çıktı.

## Bölüm 3: Teknoloji incelemesi

### 3.1 Giriş

Projemiz üç teknik iş yapıyor: açık kaynaklardan veri çekmek, iklim katmanlarını noktalara eşlemek ve bir sınıflandırıcıyla uygunluk tahmini yapmak. Bu incelemenin amacı, her iş için seçtiğimiz aracı alternatifleriyle karşılaştırmak ve seçimimizin sınırlarını belirlemek. Model seçimi, literatürde en çok tartışılan konu olduğu için ağırlığı ona veriyoruz.

### 3.2 Teknolojilere genel bakış

| Araç | Amacı | Temel özellik | Yaygın kullanım |
| --- | --- | --- | --- |
| Python ve Google Colab | Çalışma ortamı | Ücretsiz, kurulum gerektirmiyor, Google Drive ile önbellek | Veri bilimi eğitimi ve prototipleme |
| GBIF API (requests) | Tür kayıtlarını indirmek | Ülke ve tür filtreleri, sayfalama (sayfa başına 300 kayıt) | Biyoçeşitlilik araştırmalarının standart veri kapısı |
| rasterio | GeoTIFF iklim katmanlarını okumak | Koordinattan piksel değerini örnekleme | Uydu ve iklim verisi işleme |
| scikit-learn HistGradientBoostingClassifier | Uygunluk tahmini | Histogram tabanlı gradyan artırma, hızlı, eksik değerleri kendisi işliyor | Tablo verisinde sınıflandırma |
| scikit-learn BallTree (haversine) | En yakın komşu araması | Küre üzerinde mesafe | Mesafe baseline'ı ve kıyı karelerini doldurma |
| Bootstrap (NumPy) | Belirsizlik ölçümü | 1.000 tekrarla AUC güven aralığı | Model karşılaştırma |

### 3.3 Projeyle ilgisi

Her araç belirli bir zorluğu çözüyor:

- **GBIF API** sayesinde 77 ülkenin kayıtlarını tek bir kodla, aynı biçimde indiriyoruz. Aynı kod ileride güncel kayıtlarla yeniden çalıştırılabiliyor.
- **rasterio**, aynı kodla hem bugünkü hem de 12 gelecek iklim dosyasını okuyor. Bu, modelin geleceğe aktarılmasını kolaylaştırıyor.
- **HistGradientBoosting**, iklim değişkenleri arasındaki doğrusal olmayan ilişkileri (örneğin "kış çok soğuksa yaz sıcaklığı önemsiz") özel ayar gerektirmeden öğreniyor. Yaklaşık 30.000 satırlık eğitim seti için GPU gerekmiyor.
- **BallTree ve bootstrap**, modelin gerçekten işe yaradığını göstermemizi sağlıyor: Mesafe baseline'ını kuruyor ve sonuçların tesadüf olmadığını güven aralığıyla kanıtlıyor.

### 3.4 Karşılaştırma ve değerlendirme

Model için beş alternatifi değerlendirdik:

| Yöntem | Türü | Maliyet | Kullanım kolaylığı | Veri ihtiyacı | Güçlü yönü | Zayıf yönü |
| --- | --- | --- | --- | --- | --- | --- |
| Bioclim (iklim zarfı) | Kural tabanlı | Ücretsiz | Çok kolay | Sadece kayıtlar | Anlaşılır, baseline olarak ideal | Değişkenler arası etkileşimi görmüyor |
| CLIMEX | Mekanistik | Ücretli yazılım | Zor, biyoloji bilgisi gerekiyor | Laboratuvar parametreleri | Biyolojik açıklama, yeni iklimlere güvenle aktarım | Lisans maliyeti, parametre ayarı uzmanlık istiyor |
| MaxEnt | Korelatif | Ücretsiz (Java) | Orta | Kayıtlar ve arka plan | Tür dağılımında en yaygın yöntem | Python içinde doğrudan yok, ayrı araç gerekiyor |
| Rastgele orman | Korelatif, ML | Ücretsiz | Kolay | Kayıtlar ve arka plan | Sağlam, aşırı öğrenmeye dirençli | Dengesiz sınıflarda ayar istiyor |
| **HistGradientBoosting (seçimimiz)** | Korelatif, ML | Ücretsiz | Kolay | Kayıtlar ve arka plan | Hızlı, yüksek doğruluk, scikit-learn içinde | Bilinmeyen iklimlere ekstrapolasyonda güvenilmez olabilir |

**Neden HistGradientBoosting?** Valavi vd. (2022) karşılaştırmasında en iyi sonuçları topluluk modelleri ve ayarlanmış rastgele orman verdi; HistGradientBoosting de aynı ağaç tabanlı yöntem ailesinden. Seçimimizin asıl gerekçesi kendi testimiz: Model, Türkiye verisinde iki baseline'ı açık farkla geçti. Ayarlanmış rastgele ormanla karşılaştırma henüz yapılmadı ve sonraki adımlar arasında. scikit-learn içinde olduğu için tüm kod tek bir Colab defterinde kalıyor ve kurs müfredatıyla uyumlu. CLIMEX'i maliyet ve uzmanlık gereksinimi nedeniyle eleştirel karşılaştırma için literatürden okuyoruz, kendimiz çalıştırmıyoruz. Bioclim'i ise model karşısında baseline olarak kullanıyoruz: Model Bioclim'i geçemeseydi makine öğrenmesine gerek olmadığını söyleyecektik.

**Ölçeklenebilirlik ve performans:** Türkiye ızgarası (~3.700 kare) bugün ve 12 gelecek senaryosu için aynı modelle tahmin ediliyor; işlem ücretsiz Colab'da çalışıyor. Aynı kod, başka bir istilacı tür için yalnızca tür adı değiştirilerek çalıştırılabiliyor.

### 3.5 Kullanım örnekleri

- **Gradyan artırmalı ağaçlar ekolojide:** Elith vd. (2008), "boosted regression trees" yöntemini ekolojistler için rehber olarak tanıttı. Yöntem o günden beri tür dağılım modellemesinde yaygın kullanılıyor.
- **CLIMEX kokarcada:** Kriticos vd. (2017) dünya haritasını, Stoeckli vd. (2020) İsviçre haritasını CLIMEX ile üretti. Bu çalışmalar biyosekuriti ve mücadele planlamasında kullanılıyor.
- **MaxEnt kokarcada ve Türkiye'de:** Zhu vd. (2012) kokarcanın potansiyel dağılımını MaxEnt ile, Farooq (2025) *Bidens frondosa*'nın Türkiye'deki uygunluğunu MaxEnt ile tahmin etti.
- **GBIF ve WorldClim:** Fick ve Hijmans (2017) tarafından yayımlanan WorldClim 2, tür dağılımı çalışmalarında en çok kullanılan iklim verisidir. GBIF ise küresel takımların istilacı tür çalışmalarında kullandığı ana kayıt kaynağıdır; Stoeckli vd. (2020) de vatandaş bilimi kayıtlarıyla doğrulama yaptı.

### 3.6 Sınırlılıklar ve geliştirme alanları

1. **Eksik değer davranışı:** HistGradientBoosting boş değerleri hata vermeden bir dala yönlendiriyor. Bu özellik bizde bir hataya yol açtı: 335 boş kıyı karesi sessizce yüksek riske atıldı. **Çözüm:** Tahmin öncesi boş değer kontrolü ve BallTree ile komşu değerle doldurma.
2. **Sadece varlık verisi:** Sınıflandırıcı, var/yok verisi için tasarlandı. Bizde "yok" bilgisi yok, arka plan noktaları kullanıyoruz. Bu yüzden çıkan skor bir olasılık değil, göreli uygunluk.
3. **Örnekleme yanlılığı:** Model, vatandaş gözleminin yoğun olduğu yerleri öğrenebilir. **Kontrol:** İstanbul hariç ve zor negatif testleri.
4. **Yeni iklimlere ekstrapolasyon:** Ağaç modelleri eğitimde görülmeyen iklim değerlerinde sabit tahmin verir. Gelecekte Türkiye'nin bazı bölgeleri eğitim verisindeki en sıcak değerleri aşabilir. **Geliştirme:** Ekstrapolasyon alanlarını (MESS benzeri bir kontrolle) haritada işaretlemek.
5. **Çözünürlük:** ~18 km'lik ızgara, Stoeckli vd.'nin 2 km'lik modelinden kaba. Vadi ve rakım farkları kaybolabiliyor. **Geliştirme:** 2,5 yay dakikalık (~4,5 km) WorldClim verisi denenebilir.
6. **İklim modeli belirsizliği:** Üç CMIP6 modeli farklı sonuç verebiliyor. Şu an "3 modelden en az 2'si uygun buluyor" kuralıyla uzlaşı alıyoruz.

### 3.7 Sonuç

Seçtiğimiz teknoloji yığını (Python, GBIF API, rasterio, scikit-learn) tamamen ücretsiz, tek bir Colab defterinde çalışıyor ve başka türlere kolayca uyarlanabiliyor. HistGradientBoosting, literatürde güçlü bulunan bir yöntem ailesinden geliyor ve bizim testimizde basit kural tabanlı yöntemi açık farkla geçti.

En önemli ders, aracın kolaylığının bir risk de taşıması: Eksik değerleri sessizce işleyen bir model, veri hatasını gizleyebiliyor. Bu yüzden projemizin katkısı sadece model değil, modelin etrafına kurduğumuz kontroller: baseline'lar, bağımsız Türkiye testi, sağlamlık testleri ve veri kontrolleri.

## Bölüm 4: Samuray arısı ve biyolojik mücadele

Samuray arısını (*Trissolcus japonicus*) ayrı bir iklim modeliyle projeye eklemeyi planladık. Ancak veri incelemesi bunun için yeterli bağımsız kayıt olmadığını gösterdi (inceltme sonrası 53 nokta). Bu yüzden arıyı model olarak değil, literatür ve öneriler katmanı olarak ele alıyoruz.

### 4.1 Neden önemli?

Samuray arısı, kokarcanın yumurtalarını parazitleyen doğal düşmanıdır ve Bakanlığın mücadele planının merkezindedir. Salım sayısı 2023'te 22 bin, 2024'te 207 bin, 2025'te yaklaşık 1 milyon 156 bin, 2026'da 40 ilde 1 milyon 650 bin oldu ([Tarım ve Orman Bakanlığı, 2026](https://www.tarimorman.gov.tr/Haber/7203/Bakan-Yumakli-Kahverengi-Kokarcaya-Karsi-1-Milyon-650-Bin-Samuray-Arisi-Salimi-Yaptik)). Bakanlığa göre salımlar zararlının bulunduğu ve risk altında görülen illere yapılıyor. Kokarca risk haritası, bu salımların gelecekte nereye yönlendirileceği sorusuyla doğrudan ilgili.

### 4.2 Literatür

- **Avila ve Charles (2018)** arının küresel potansiyel dağılımını CLIMEX ile modelledi. Birçok ılıman, Akdeniz ve subtropik bölgenin arının yerleşmesine uygun olabileceğini buldu. Harita, Yeni Zelanda'da olası salım yerlerini seçmek için kullanıldı.
- **Yonow vd. (2021)** iki *Trissolcus* türünün ve kokarcanın CLIMEX haritalarını üst üste koyarak arıların kokarcanın yayıldığı alanları ne kadar kapsadığını inceledi.
- **Tortorici vd. (2023)** iki arı türü ile kokarcanın coğrafi örtüşmesini inceledi. Arıların uygunluk alanının kokarcanın anavatanını tamamen kapsadığını buldu.
- **Zhu vd. (2024)** kokarca, samuray arısı ve bir mikrosporidyum için bugünkü ve 2070'ler iklimini modelledi. Üç türün uygunluk alanlarının büyük ölçüde örtüştüğünü gösterdi.

**Boşluk:** Türkiye için kokarca ile arının iklim uygunluğunu karşılaştıran bir çalışma bulamadık.

### 4.3 Veri yeterliliği

| Ülke | Ham kayıt | İnceltme sonrası (5 km) |
| --- | --- | --- |
| İtalya | 573 | 2 |
| İsviçre | 548 | 1 |
| ABD | 74 | 24 |
| Çin | 20 | 7 |
| Fransa | 20 | 2 |
| Kanada | 14 | 4 |
| Japonya | 13 | 3 |
| Almanya | 9 | 8 |
| Rusya | 2 | 2 |
| Türkiye | 0 | 0 |
| **Toplam** | **1.273** | **53** |

*Kaynak: GBIF Occurrence API, koordinatlı ve coğrafi sorunu olmayan kayıtlar, Kasım 2026. Konum hatası 5 km'den büyük kayıtlar elendi.*

**Bulgular:**

- İtalya ve İsviçre'deki 1.121 kayıt yalnızca 3 kareden geliyor. Bu kayıtlar birkaç izleme noktasında tekrar tekrar alınmış. Ham sayı, gerçek veri miktarını yaklaşık 24 kat abartıyor.
- Anavatandan (Çin, Japonya) yalnızca 10 bağımsız nokta var. Arının doğal olarak yaşadığı nemli subtropik iklimler veride neredeyse yok.
- Türkiye'den hiç kayıt yok. Bakanlığın salımları GBIF'e girmemiş, bu yüzden Türkiye'de bağımsız test yapılamaz.

**Karar:** Kokarca modeli 10.536 eğitim ve 105 test noktasıyla kuruldu. 53 nokta, üstelik dokuz ülkeye dağılmış ve test verisi olmadan, güvenilir bir model için yeterli değil. Bu veriyle kurulan bir harita, arının nerede yaşayabileceğinden çok nerede arandığını gösterirdi. Bu nedenle arı için model kurmuyoruz.

**Bilerek yapmadığımız şey:** "Bu ilde arı salındı mı?" bilgisini kokarca modeline girdi olarak eklemedik. Salımlar kokarcanın zaten bulunduğu illere yapıldığı için model "arı varsa risk yüksek" gibi yanıltıcı bir ilişki öğrenirdi. Ayrıca gelecekteki salım yerleri bilinmediği için bu değişken iklim senaryolarında kullanılamazdı.

### 4.4 Projede nasıl kullanıyoruz

1. **Literatür karşılaştırması:** Kokarca haritamızdaki yüksek riskli bölgeleri (Karadeniz, Marmara) yayımlanmış arı uygunluk haritalarıyla nitel olarak karşılaştırıyoruz.
2. **Öneri:** Haritamız, kokarcanın gelecekte kaydığı bölgeleri (Batı ve Doğu Karadeniz) salım planlaması için aday olarak gösteriyor.
3. **Gelecek çalışma:** Bakanlığın salım ve yerleşme izleme verisi açılırsa, aynı kod arı için de çalıştırılabilir ve kokarca ile arının örtüşme haritası çıkarılabilir. Bu harita "arının yerleşemeyeceği ama kokarcanın yayılacağı bölgeleri" (biyolojik mücadele açığı) gösterirdi.

**Sınır:** İklimin uygun olması, arının kokarcayı ne kadar azaltacağını göstermez. Etkinlik ancak saha izlemesiyle ölçülebilir.

## Kaynakça

**Makaleler**

- Ak, K., Uluca, M., Aydın, Ö. ve Göktürk, T. (2019). Important invasive species and its pest status in Turkey: *Halyomorpha halys* (Stål) (Heteroptera: Pentatomidae). *Journal of Plant Diseases and Protection*, 126(5), 401–408. doi:10.1007/s41348-019-00243-7
- Arslan, E. S., Gülçin, D., Sarıkaya, A. G., Ölmez, Z., Gülcü, S., Şen, İ. ve Örücü, Ö. K. (2021). Kokulu ardıç'ın (*Juniperus foetidissima* Willd.) günümüz ve gelecekteki potansiyel yayılışının makine öğrenmesi ile modellenmesi. *European Journal of Science and Technology (EJOSAT)*, Özel Sayı 22, 1–12.
- Elith, J., Leathwick, J. R. ve Hastie, T. (2008). A working guide to boosted regression trees. *Journal of Animal Ecology*, 77(4), 802–813. doi:10.1111/j.1365-2656.2008.01390.x
- Eyring, V., Bony, S., Meehl, G. A., Senior, C. A., Stevens, B., Stouffer, R. J. ve Taylor, K. E. (2016). Overview of the Coupled Model Intercomparison Project Phase 6 (CMIP6) experimental design and organization. *Geoscientific Model Development*, 9(5), 1937–1958. doi:10.5194/gmd-9-1937-2016
- Farooq, S. (2025). Climate change will increase the habitat suitability of *Bidens frondosa* L. in Türkiye: Implications for future invasion and management. *Harran Tarım ve Gıda Bilimleri Dergisi*, 29(3), 529–548. doi:10.29050/harranziraat.1740997
- Fick, S. E. ve Hijmans, R. J. (2017). WorldClim 2: New 1-km spatial resolution climate surfaces for global land areas. *International Journal of Climatology*, 37(12), 4302–4315. doi:10.1002/joc.5086
- Kalkan, Ç. ve Satar, S. (2023). [Türkiye'nin Doğu Akdeniz Bölgesi için yeni bir istilacı tür: *Halyomorpha halys* (Stål)](https://dergipark.org.tr/en/pub/cutarim/article/1386924). *Çukurova Tarım ve Gıda Bilimleri Dergisi*, 38(2), 381–392. doi:10.36846/CJAFS.2023.126
- Kistner, E. J. (2017). [Climate change impacts on the potential distribution and abundance of the brown marmorated stink bug with special reference to North America and Europe](https://bioone.org/journals/environmental-entomology/volume-46/issue-6/nvx157/Climate-Change-Impacts-on-the-Potential-Distribution-and-Abundance-of/10.1093/ee/nvx157.full). *Environmental Entomology*, 46(6). doi:10.1093/ee/nvx157
- Kriticos, D. J., Kean, J. M., Phillips, C. B., Senay, S. D., Acosta, H. ve Haye, T. (2017). [The potential global distribution of the brown marmorated stink bug, *Halyomorpha halys*, a critical threat to plant biosecurity](https://link.springer.com/article/10.1007/s10340-017-0869-5). *Journal of Pest Science*, 90(4), 1033–1043.
- Pedregosa, F. vd. (2011). Scikit-learn: Machine learning in Python. *Journal of Machine Learning Research*, 12(85), 2825–2830.
- Stoeckli, S., Felber, R. ve Haye, T. (2020). [Current distribution and voltinism of the brown marmorated stink bug, *Halyomorpha halys*, in Switzerland and its response to climate change using a high-resolution CLIMEX model](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7658091/). *International Journal of Biometeorology*, 64, 2019–2032.
- Valavi, R., Guillera-Arroita, G., Lahoz-Monfort, J. J. ve Elith, J. (2022). [Predictive performance of presence-only species distribution models: A benchmark study with reproducible code](https://doi.org/10.1002/ecm.1486). *Ecological Monographs*, 92(1), e01486.
- Zhu, G., Bu, W., Gao, Y. ve Liu, G. (2012). [Potential geographic distribution of brown marmorated stink bug invasion (*Halyomorpha halys*)](https://pmc.ncbi.nlm.nih.gov/articles/PMC3283620). *PLoS ONE*, 7(2), e31246.

**Samuray arısı kaynakları**

- Avila, G. A. ve Charles, J. G. (2018). [Modelling the potential geographic distribution of *Trissolcus japonicus*: a biological control agent of the brown marmorated stink bug, *Halyomorpha halys*](https://link.springer.com/article/10.1007%2Fs10526-018-9866-8). *BioControl*. doi:10.1007/s10526-018-9866-8
- Yonow, T., Kriticos, D. J., Ota, N., Avila, G. A., Hoelmer, K. A., Chen, H. ve Caron, V. (2021). [Modelling the potential geographic distribution of two *Trissolcus* species for the brown marmorated stink bug, *Halyomorpha halys*](https://pmc.ncbi.nlm.nih.gov/articles/PMC8229174). *Insects*, 12(6), 491. doi:10.3390/insects12060491
- Tortorici, F., Bombi, P., Loru, L., Mele, A. vd. (2023). [*Halyomorpha halys* and its egg parasitoids *Trissolcus japonicus* and *T. mitsukurii*: the geographic dimension of the interaction](https://doi.org/10.3897/neobiota.85.102501). *NeoBiota*, 85, 197–221.
- Zhu, G., Gutierrez Illan, J., Hajek, A. E., Nielsen, A. L., Leskey, T. C., Walgenbach, J. F., Beers, E. H. ve Crowder, D. W. (2024). [Assessing geographic dimensions of biological control for *Halyomorpha halys* in United States](https://wpcdn.web.wsu.edu/wp-labs/uploads/sites/2701/2025/01/Zhu-2024_Entomologia-Generalis.pdf). *Entomologia Generalis*, 44(4), 895–904. doi:10.1127/entomologia/2024/2528
- Tarım ve Orman Bakanlığı (04.08.2026). [Bakan Yumaklı: Kahverengi kokarcaya karşı 1 milyon 650 bin samuray arısı salımı yaptık](https://www.tarimorman.gov.tr/Haber/7203/Bakan-Yumakli-Kahverengi-Kokarcaya-Karsi-1-Milyon-650-Bin-Samuray-Arisi-Salimi-Yaptik).

**Kurumsal kaynaklar**

- Tarım ve Orman Bakanlığı. Kahverengi Kokarca Eylem Planı (2023–2025) ve Kahverengi Kokarca Sıkça Sorulan Sorular.
- Tarım ve Orman Bakanlığı haberleri: 207 bin samuray arısı salımı (2024); 1 milyondan fazla hane ilaçlandı (14.10.2025); 1,65 milyon samuray arısı (2026).

**Veri kaynakları**

- GBIF.org. *Halyomorpha halys* kayıtları, GBIF Occurrence API, erişim Kasım 2026. [gbif.org](https://www.gbif.org)
- WorldClim 2.1 tarihsel iklim verisi (1970–2000) ve CMIP6 alt ölçeklenmiş projeksiyonları (ACCESS-CM2, MPI-ESM1-2-HR, IPSL-CM6A-LR; SSP2-4.5, SSP5-8.5). [worldclim.org](https://www.worldclim.org)

*Not: Tüm künyeler yayıncı veya dizin sayfalarından kontrol edildi (Kasım 2026).*
