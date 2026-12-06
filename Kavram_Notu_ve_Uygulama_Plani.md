# Kavram Notu ve Uygulama Planı

## Proje adı: İklim Değişikliği Altında Kahverengi Kokarca Risk Haritası – Türkiye, Bugün ve 2040

Samsung Innovation Campus – Yapay Zekâ Capstone Projesi · Grup 10 · Aralık 2026

### Ekip üyeleri

1. İremsultan Geyik
2. [Ad Soyad]
3. [Ad Soyad]
4. [Ad Soyad]

---

# Kavram Notu

## 1. Proje özeti

Kahverengi kokarca (*Halyomorpha halys*), 300'den fazla bitkiyle beslenen, Doğu Asya kökenli istilacı bir böcektir. Türkiye'de ilk kez 2017'de görüldü. Bugün Karadeniz ve Marmara'daki meyve, sebze ve tarla ürünlerine zarar veriyor. Tarım ve Orman Bakanlığı tuzak kuruyor, kışlakları ilaçlıyor ve doğal düşmanı olan samuray arısını salıyor. 2026'da 40 ilde 1,65 milyon samuray arısı salındı. Ama bu kaynaklar sınırlı ve riskin nerede, ne zaman artacağını gösteren bir harita yok.

**Problem:** Türkiye'de hangi bölgelerin bugün ve iklim değişikliği altında önümüzdeki yıllarda kokarca için uygun olduğu bilinmiyor. Bu yüzden izleme ve mücadele kaynakları riskin ortaya çıkmasından sonra yönlendiriliyor.

**Çözümümüz:** Dünya genelindeki kokarca kayıtlarını ve iklim verisini kullanan bir makine öğrenmesi modeli kuruyoruz. Model Türkiye için bugünkü, 2021–2040 ve 2041–2060 dönemlerine ait iklim uygunluk haritaları üretiyor. Haritalar il ve bölge düzeyinde özetlenecek ve bir web uygulamasıyla kullanıcılara sunulacak.

**Olası etki:** Bakanlık ve il müdürlükleri tuzak, ilaçlama ve samuray arısı salımını riskin artacağı bölgelere önceden yönlendirebilir. İlacın yalnızca riskli bölgelerde kullanılması gereksiz ilaç kullanımını azaltır.

| SDG | Hedef | Projenin katkısı |
| --- | --- | --- |
| **SDG 15** Karasal yaşam | 15.8 İstilacı türlerin etkisini azaltmak | İstilacı bir türün yayılma riskini önceden göstermek |
| **SDG 2** Açlığa son | 2.4 Sürdürülebilir ve iklime dayanıklı tarım | Ürün kaybını önlemeye yönelik erken uyarı |
| **SDG 13** İklim eylemi | 13.1 İklim değişikliğine uyum kapasitesi | İklim senaryolarına göre riskin nasıl kayacağını göstermek |
| **SDG 12** Sorumlu üretim | 12.4 Kimyasalların çevreye etkisini azaltmak | İlacı yalnızca riskli bölgelerde kullanmak |

## 2. Hedefler

1. **Doğru bir model:** Türkiye'deki bağımsız kayıtlarda en az 0,85 AUC'ye ulaşan ve basit iklim zarfı yöntemini (Bioclim) istatistiksel olarak anlamlı farkla geçen bir iklim uygunluk modeli kurmak.
2. **Güvenilirliği kanıtlamak:** Modeli İstanbul kayıtları çıkarıldığında, zor negatif örneklerle ve değişken önemi analiziyle test etmek. Modelin eğitim verisinin dışında kaldığı iklimleri (ekstrapolasyon alanlarını) haritada işaretlemek.
3. **Gelecek haritaları:** Bugün, 2021–2040 (ana sonuç) ve 2041–2060 (ek bilgi) için 3 iklim modeli ve 2 salım senaryosuyla risk haritaları üretmek.
4. **Karar desteği:** Sonuçları 81 il ve 7 bölge için tablolara dönüştürmek ve riskin hangi illerde artacağını göstermek.
5. **Erişilebilir bir araç:** Kullanıcının dönem ve senaryo seçip ilini görebileceği bir Streamlit web uygulaması yayınlamak.

Bu hedefler doğrudan problemi çözüyor: Bugün "kokarca nerede görüldü?" sorusuna göre çalışan mücadele, "kokarca nereye gidecek?" sorusuna göre planlanabilir hale geliyor.

## 3. Arka plan

Kokarca Türkiye'de ilk kez 2017'de görüldü ve kısa sürede Karadeniz ve Marmara'ya yayıldı ve 2023'te Adana'da kaydedildi. Böcek meyvenin özsuyunu emerek ürünü pazarlanamaz hale getiriyor. Kışı evlerde ve depolarda geçirdiği için kentlerde de sorun yaratıyor.

**Mevcut çözümler:**
- **Bakanlığın eylem planı:** Feromon tuzakları, kışlak ilaçlaması (2025'te 1 milyondan fazla hane) ve samuray arısı salımı. Salımlar zararlının görüldüğü ve risk altında görülen illere yapılıyor, ancak riskin gelecekte nereye kayacağını gösteren bir araç kullanılmıyor.
- **Uluslararası modeller:** Kriticos vd. (2017) dünya geneli, Stoeckli vd. (2020) İsviçre için CLIMEX modelleri kurdu. Bu modeller pahalı bir yazılım ve laboratuvar verisi gerektiriyor ve Türkiye'yi ayrıca ele almıyor.
- **Türkiye çalışmaları:** Ak vd. (2019) ve Kalkan ve Satar (2023) türün yayılışını saha çalışmalarıyla belgeledi. Ama bu çalışmalar tahmin yapmıyor.

**Neden makine öğrenmesi?** Kokarcanın 77 ülkeden on binlerce kaydı var. Makine öğrenmesi, bu kayıtlardan türün hangi iklim koşullarını sevdiğini laboratuvar deneyi gerekmeden öğrenebiliyor. Kış soğuğu, yaz sıcaklığı ve yağış arasındaki doğrusal olmayan ilişkileri yakalayabiliyor ve yeni kayıtlar geldikçe kolayca güncellenebiliyor. İlk denememizde model, basit kural tabanlı yöntemi Türkiye verisinde 0,10 AUC farkla geçti (0,904'e karşı 0,803).

## 4. Yöntem

Proje bir **tür dağılım modeli** (species distribution model) kuruyor. Bu tür modeller, bir türün bulunduğu yerlerin iklimini rastgele seçilmiş yerlerin iklimiyle karşılaştırarak türün hangi koşullarda yaşayabileceğini öğrenir.

1. **Problem kurgusu:** İkili sınıflandırma. Kokarca kayıtları 1, kayıtların çevresinden seçilen 20.000 rastgele arka plan noktası 0 olarak etiketleniyor. Girdi, 8 biyoiklim değişkeni (BIO1, 5, 6, 10, 11, 12, 15, 17).
2. **Ana model: HistGradientBoostingClassifier (scikit-learn).** Karar ağaçlarını sırayla ekleyen gradyan artırma yöntemi. Hızlı, tablo verisinde başarılı ve değişkenler arası etkileşimleri kendiliğinden öğreniyor.
3. **Karşılaştırma modeli: Dengelenmiş rastgele orman.** Valavi vd. (2022) karşılaştırmasında en iyi yöntemler arasında yer aldığı için ikinci model olarak denenecek. İki modelden Türkiye testinde daha iyi olan seçilecek.
4. **Baseline'lar:** (a) Mesafe kuralı: en yakın bilinen kayda uzaklık. (b) Bioclim: kayıtların %5–%95 iklim aralığına giren yerler. Model bu iki basit yöntemi geçemezse makine öğrenmesine gerek olmadığını kabul edeceğiz.
5. **Değerlendirme:** Türkiye eğitimden tamamen çıkarılıyor. Model 105 bağımsız Türkiye kaydı ve 2.000 rastgele noktayla test ediliyor. Ölçüt AUC; belirsizlik 1.000 tekrarlı bootstrap ile güven aralığı olarak veriliyor.
6. **Sağlamlık testleri:** İstanbul kayıtları hariç test, kayıtlara 150 km içinden seçilen zor negatiflerle test, permütasyon ile değişken önemi ve MESS benzeri ekstrapolasyon kontrolü.
7. **Gelecek projeksiyonu:** Eğitilen model, 3 iklim modeli (ACCESS-CM2, MPI-ESM1-2-HR, IPSL-CM6A-LR) ve 2 senaryo (SSP2-4.5, SSP5-8.5) için gelecek iklim verisine uygulanıyor. Bir kare, 3 modelden en az 2'si uygun bulursa "uygun" sayılıyor (çoğunluk oyu). Eşik, eğitim kayıtlarının %90'ını kapsayan skor (10. yüzdelik).

## 5. Mimari tasarım diyagramı

![Sistem mimarisi](mimari.png)

| Bileşen | Rolü |
| --- | --- |
| **1. Veri kaynakları** | Kokarca kayıtları GBIF API'den, iklim katmanları WorldClim'den, il sınırları geoBoundaries'den otomatik olarak indiriliyor. |
| **2. Ön işleme** | Hatalı konumları eliyor. Aynı 5 km'lik karedeki kayıtları teke indiriyor ve tek bir ülkenin modeli ele geçirmemesi için ülke başına sınır koyuyor. Her noktaya iklim değerlerini ekliyor ve arka plan noktalarını üretiyor. |
| **3. Modelleme** | Ana modeli, karşılaştırma modelini ve iki baseline'ı eğitiyor. Uygun/uygun değil ayrımı için eşiği belirliyor. |
| **4. Değerlendirme** | Modelleri Türkiye'nin bağımsız kayıtlarıyla test ediyor ve sağlamlık testlerini yapıyor. En iyi modeli seçiyor. |
| **5. Projeksiyon** | Seçilen modeli Türkiye ızgarasına (yaklaşık 18 km'lik 3.800 kare) bugünkü ve 12 gelecek iklim senaryosuyla uyguluyor. Gelecek verisinde boş gelen kıyı karelerini komşu karenin değeriyle dolduruyor. |
| **6. Çıktılar** | Izgara tahminleri, il ve bölge tabloları, haritalar ve eğitilmiş model Google Drive'a kaydediliyor. Uygulama bu dosyaları okuyor, modeli yeniden çalıştırmıyor. |
| **7. Streamlit uygulaması** | Kullanıcı dönem (bugün, 2021–2040, 2041–2060) ve senaryo seçip haritayı görüyor. Bir il seçince o ilin risk özeti ve modelin güvenilir olmadığı alanlar için uyarı çıkıyor. |

## 6. Veri kaynakları

Kokarca kayıtları açık erişimli [GBIF](https://www.gbif.org) (Küresel Biyoçeşitlilik Bilgi Altyapısı) API'sinden alınıyor. Bunlar, çoğu vatandaş bilimi gözlemi olan konum ve tarih bilgili tablo verileri. Konum hatası 5 km'den büyük kayıtlar elendikten, 5 km'lik karelerle inceltildikten ve ülke başına 1.500 kayıt sınırı konduktan sonra 73 ülkeden 10.536 eğitim noktası ve Türkiye'den 105 bağımsız test noktası kaldı. İklim verisi, 1970–2000 ortalamasını veren [WorldClim 2.1](https://www.worldclim.org) ile aynı sitenin CMIP6 gelecek projeksiyonlarından geliyor. Bunlar yaklaşık 18 km çözünürlüklü GeoTIFF raster dosyaları ve noktalara rasterio ile ekleniyor. İl düzeyi özetler için açık lisanslı geoBoundaries il sınırları kullanılacak. Veri incelemesinde üç sorun bulduk ve önlem aldık: kayıtların Avrupa ve İstanbul ağırlıklı olması (ülke sınırı ve İstanbul hariç test), gelecek iklim dosyalarında 335 kıyı karesinin boş gelmesi (komşu kareyle doldurma) ve Türkiye kayıtlarının eğitim verisinin sıcak ve kuru ucunda kalması (ekstrapolasyon kontrolü).

## 7. Literatür incelemesi

Literatür, kokarcanın yayılışının büyük ölçüde iklimle, özellikle kış soğuğu ve yaz sıcaklığıyla sınırlandığında birleşiyor. Kriticos vd. (2017) ve Stoeckli vd. (2020) bunu CLIMEX modelleriyle gösterdi; Stoeckli vd. ayrıca iklim ısındıkça türün daha yükseklere çıkacağını öngördü. Zhu vd. (2012) korelatif bir yöntemle (MaxEnt) az sayıda iklim değişkeni kullanmanın modelin yeni bölgelere aktarılabilirliğini artırdığını buldu. Valavi vd. (2022) 225 tür üzerinde yaptığı karşılaştırmada ağaç tabanlı makine öğrenmesi yöntemlerinin güçlü olduğunu ve modellerin bağımsız veriyle değerlendirilmesi gerektiğini gösterdi. Türkiye'de ise Ak vd. (2019) ve Kalkan ve Satar (2023) türün yayılışını belgeledi ama tahmin yapmadı. Projemiz bu çalışmaları üç yönden genişletiyor: Türkiye için kokarcaya özel ilk makine öğrenmesi modelini kuruyor, modeli Türkiye kayıtlarıyla bağımsız olarak test ediyor ve güncel CMIP6 senaryolarıyla 2040 ve 2060 için il düzeyinde risk tahmini yapıyor.

---

# Uygulama Planı

## 1. Teknoloji yığını

| Katman | Teknoloji | Kullanım amacı |
| --- | --- | --- |
| Programlama dili | Python 3 | Projenin tamamı |
| Çalışma ortamı | Google Colab, Google Drive | Kod, eğitim ve veri önbelleği; GPU gerekmiyor |
| Veri toplama | requests, GBIF API | Kokarca kayıtlarını indirmek |
| Veri işleme | pandas, NumPy | Temizlik, inceltme, tablolar |
| Coğrafi veri | rasterio, geopandas, scikit-learn BallTree | İklim rasterlarını okumak, il sınırlarıyla eşlemek, mesafe hesapları |
| Makine öğrenmesi | scikit-learn (HistGradientBoostingClassifier, RandomForestClassifier, roc_auc_score, permutation_importance) | Modelleme ve değerlendirme |
| Model kaydı | joblib | Eğitilmiş modeli saklamak |
| Görselleştirme | matplotlib, folium | Statik ve etkileşimli haritalar |
| Uygulama ve yayın | Streamlit, Streamlit Community Cloud | Web uygulaması; ücretsiz yayın |
| Sürüm kontrolü | Git, GitHub | Kod ve dokümanların paylaşımı |
| Donanım | Kişisel bilgisayar, Colab CPU | Ek donanım gerekmiyor |

## 2. Zaman çizelgesi

Bugün itibarıyla veri toplama ve ilk model tamamlandı. Kalan iş 3 Aralık 2026 ile 15 Ocak 2027 arasında, 6 haftada bitecek.

![Proje zaman çizelgesi](gantt.png)

| Aşama | Görevler | Başlangıç | Bitiş | Durum |
| --- | --- | --- | --- | --- |
| Veri toplama ve ön işleme | GBIF ve WorldClim indirme, temizlik, inceltme, arka plan noktaları | 01.11.2026 | 28.11.2026 | Tamamlandı |
| İlk model ve baseline'lar | HistGradientBoosting, mesafe kuralı, Bioclim, ilk Türkiye testi | 10.11.2026 | 28.11.2026 | Tamamlandı |
| Veri güncelleme | GBIF verisini güncellemek, il sınırlarını eklemek | 03.12.2026 | 09.12.2026 | Planlandı |
| Model geliştirme | Dengelenmiş rastgele orman, hiperparametre ayarı, model seçimi | 07.12.2026 | 16.12.2026 | Planlandı |
| Eğitim ve değerlendirme | Bootstrap, sağlamlık testleri, MESS kontrolü, 2,5' çözünürlük denemesi | 14.12.2026 | 23.12.2026 | Planlandı |
| Projeksiyon ve analiz | 12 senaryo, il ve bölge tabloları, haritalar | 21.12.2026 | 28.12.2026 | Planlandı |
| Uygulama geliştirme | Streamlit arayüzü, harita, il seçimi, uyarılar | 26.12.2026 | 08.01.2027 | Planlandı |
| Deployment | Streamlit Cloud'da yayın, 2–3 kullanıcıyla test | 05.01.2027 | 10.01.2027 | Planlandı |
| Final | Final raporu, sunum, demo videosu | 08.01.2027 | 15.01.2027 | Planlandı |

### Görev dağılım matrisi

**S** = sorumlu, **D** = destek. Her görevin tek bir sorumlusu var.

| Görev | Üye 1 – Veri | Üye 2 – Model | Üye 3 – Uygulama | Üye 4 – Rapor ve proje yönetimi |
| --- | --- | --- | --- | --- |
| Veri güncelleme, il sınırları | **S** | D | | |
| Model geliştirme ve seçimi | D | **S** | | |
| Sağlamlık testleri, değerlendirme | | **S** | | D |
| Projeksiyon ve il tabloları | **S** | D | | |
| Haritalar ve görseller | D | | **S** | |
| Streamlit uygulaması | | D | **S** | |
| Deployment ve kullanıcı testi | | | **S** | D |
| Final raporu ve sunum | D | D | D | **S** |
| Haftalık toplantı, takip, GitHub düzeni | | | | **S** |

*Ekip, isimleri rollere göre yerleştirecek.*

## 3. Kilometre taşları

| No | Kilometre taşı | Tarih | Başarı ölçütü |
| --- | --- | --- | --- |
| M1 | Veri seti hazır | 28.11.2026 ✓ | 10.536 eğitim, 105 test noktası; iklim değerleri eksiksiz |
| M2 | Model seçildi | 16.12.2026 | Türkiye testinde AUC ≥ 0,85 ve Bioclim farkının güven aralığı sıfırın üzerinde |
| M3 | Değerlendirme tamamlandı | 23.12.2026 | İstanbul hariç ve zor negatif testlerinde model baseline'ları geçiyor; ekstrapolasyon alanları belirlendi |
| M4 | Risk haritaları ve il tabloları | 28.12.2026 | 3 dönem × 2 senaryo haritası; 81 il için tablo |
| M5 | Uygulama yayında | 10.01.2027 | Herkese açık bağlantı çalışıyor; sayfa 5 saniyeden kısa sürede açılıyor; en az 2 kullanıcı denedi |
| M6 | Final teslim | 15.01.2027 | Rapor, sunum, demo videosu ve kod GitHub'da |

## 4. Zorluklar ve önlemler

| Alan | Zorluk | Önlem |
| --- | --- | --- |
| **Veri kalitesi** | Kayıtların çoğu vatandaş gözlemi; insanların çok olduğu yerler (İstanbul, Avrupa) fazla temsil ediliyor. | 5 km inceltme, ülke başına sınır, İstanbul hariç test |
| | Konum hataları ve yanlış tanımlanmış böcekler | Konum hatası > 5 km elenir; yalnızca GBIF'in sorun işaretlemediği kayıtlar |
| | Tür hâlâ yayılıyor; kayıt olmayan yer "uygun değil" demek değil. | Arka plan yaklaşımı; sonuç "olasılık" değil "göreli uygunluk" olarak sunulur |
| **Model performansı** | Model sıcak ve kuru bölgeleri (Ege) düşük tahmin ediyor. | Bu bölgeler haritada "düşük güven" olarak işaretlenir; rastgele orman karşılaştırması |
| | Gelecekte eğitimde görülmemiş iklimler oluşabilir. | MESS benzeri kontrol; bu alanlar uygulamada uyarıyla gösterilir |
| | 3 iklim modeli farklı sonuç verebilir. | Çoğunluk oyu; modeller arası uyum haritada gösterilir |
| **Teknik kısıtlar** | Colab oturumu kesilince bellekteki veri siliniyor. | Her ara sonuç Google Drive'a kaydediliyor (önbellek) |
| | Gelecek iklim dosyalarında boş kıyı kareleri | Komşu kareyle doldurma ve her çalıştırmada boş değer kontrolü |
| | Streamlit Cloud'un bellek sınırı | Uygulama hazır CSV'leri okur, modeli çalıştırmaz |
| | Ekibin veri bilimi deneyimi sınırlı | Görevler rollere bölündü; haftalık toplantı; kod yorumlarla açıklandı |

## 5. Etik değerlendirmeler

- **Veri gizliliği:** GBIF kayıtları gözlemcinin kullanıcı adını ve konumunu içerebilir. Projede yalnızca koordinat, tarih ve ülke kullanılıyor, gözlemci bilgisi saklanmıyor. Uygulama tek tek gözlem noktalarını değil, yaklaşık 18 km'lik karelerin özetini gösteriyor. Böylece hiçbir evin ya da bahçenin konumu açığa çıkmıyor.
- **Lisans ve atıf:** GBIF verileri CC0, CC BY veya CC BY-NC lisanslı; proje ticari değil. Raporda ve uygulamada GBIF ve WorldClim'e atıf yapılacak.
- **Yanlılık:** Model, gözlemcilerin yoğun olduğu kentli bölgeleri fazla, kırsal bölgeleri az temsil edebilir. Bu yüzden İstanbul hariç test yapılıyor ve uygulamada modelin sınırları açıkça yazılıyor.
- **Hedef topluluğa etkisi:**
  - *Yanlış negatif:* Model riskli bir bölgeyi "güvenli" gösterirse izleme gecikebilir. Harita, saha izlemesinin yerine değil, önceliklendirme aracı olarak sunulacak.
  - *Yanlış pozitif:* Gereksiz ilaçlamaya yol açabilir. Bu yüzden uygulamada belirsizlik gösteriliyor ve ilaç kararı için saha doğrulaması öneriliyor.
  - *Damgalama:* Bir ilin "yüksek riskli" görünmesi oradaki ürünlerin satışını olumsuz etkileyebilir. Harita bir ürünün değil iklim uygunluğunun haritası; uygulamada bu açıkça belirtilecek.
- **Çevresel etki:** Projenin amacı ilacı yalnızca riskli bölgelere yönlendirerek toplam ilaç kullanımını azaltmak (SDG 12.4).

## 6. Kaynakça

- Ak, K., Uluca, M., Aydın, Ö. ve Göktürk, T. (2019). Important invasive species and its pest status in Turkey: *Halyomorpha halys* (Stål) (Heteroptera: Pentatomidae). *Journal of Plant Diseases and Protection*, 126(5), 401–408. doi:10.1007/s41348-019-00243-7
- Eyring, V., Bony, S., Meehl, G. A., Senior, C. A., Stevens, B., Stouffer, R. J. ve Taylor, K. E. (2016). Overview of the Coupled Model Intercomparison Project Phase 6 (CMIP6) experimental design and organization. *Geoscientific Model Development*, 9(5), 1937–1958. doi:10.5194/gmd-9-1937-2016
- Fick, S. E. ve Hijmans, R. J. (2017). WorldClim 2: New 1-km spatial resolution climate surfaces for global land areas. *International Journal of Climatology*, 37(12), 4302–4315. doi:10.1002/joc.5086
- Kalkan, Ç. ve Satar, S. (2023). Türkiye'nin Doğu Akdeniz Bölgesi için yeni bir istilacı tür: *Halyomorpha halys* (Stål). *Çukurova Tarım ve Gıda Bilimleri Dergisi*, 38(2), 381–392. doi:10.36846/CJAFS.2023.126
- Kriticos, D. J., Kean, J. M., Phillips, C. B., Senay, S. D., Acosta, H. ve Haye, T. (2017). The potential global distribution of the brown marmorated stink bug, *Halyomorpha halys*, a critical threat to plant biosecurity. *Journal of Pest Science*, 90(4), 1033–1043.
- Pedregosa, F. vd. (2011). Scikit-learn: Machine learning in Python. *Journal of Machine Learning Research*, 12(85), 2825–2830.
- Stoeckli, S., Felber, R. ve Haye, T. (2020). Current distribution and voltinism of the brown marmorated stink bug, *Halyomorpha halys*, in Switzerland and its response to climate change using a high-resolution CLIMEX model. *International Journal of Biometeorology*, 64, 2019–2032.
- Valavi, R., Guillera-Arroita, G., Lahoz-Monfort, J. J. ve Elith, J. (2022). Predictive performance of presence-only species distribution models: A benchmark study with reproducible code. *Ecological Monographs*, 92(1), e01486.
- Zhu, G., Bu, W., Gao, Y. ve Liu, G. (2012). Potential geographic distribution of brown marmorated stink bug invasion (*Halyomorpha halys*). *PLoS ONE*, 7(2), e31246.
- Tarım ve Orman Bakanlığı (04.08.2026). Bakan Yumaklı: Kahverengi kokarcaya karşı 1 milyon 650 bin samuray arısı salımı yaptık. https://www.tarimorman.gov.tr/Haber/7203
- GBIF.org. *Halyomorpha halys* kayıtları, GBIF Occurrence API, erişim Kasım 2026. https://www.gbif.org
- WorldClim 2.1 ve CMIP6 alt ölçeklenmiş iklim projeksiyonları. https://www.worldclim.org
- geoBoundaries: Türkiye il sınırları (ADM1). https://www.geoboundaries.org

*Önceki teslimin tam literatür, veri ve teknoloji incelemesi bu repodaki README.md dosyasında yer alıyor.*
