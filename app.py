# Kahverengi Kokarca İklim Uygunluk Haritası – Streamlit uygulaması
# Çalıştırma: streamlit run app.py
# Gerekli dosyalar (aynı klasörde): izgara_final.csv, il_ozet.csv, tur_iller.geojson
import json
import pandas as pd
import matplotlib.pyplot as plt
import streamlit as st

st.set_page_config(page_title="Kahverengi Kokarca Risk Haritası", page_icon="🪲", layout="wide")

SENARYO = {
    "Bugün (1970–2000 iklimi)": "bugun",
    "2021–2040 · SSP2-4.5 (orta)": "2021-2040_ssp245",
    "2021–2040 · SSP5-8.5 (yüksek)": "2021-2040_ssp585",
    "2041–2060 · SSP2-4.5 (orta)": "2041-2060_ssp245",
    "2041–2060 · SSP5-8.5 (yüksek)": "2041-2060_ssp585",
}

@st.cache_data
def yukle():
    iz = pd.read_csv("izgara_final.csv")
    il = pd.read_csv("il_ozet.csv")
    with open("tur_iller.geojson", encoding="utf-8") as f:
        gj = json.load(f)
    sinirlar = []
    for ft in gj["features"]:
        g = ft["geometry"]
        poligonlar = [g["coordinates"]] if g["type"] == "Polygon" else g["coordinates"]
        for p in poligonlar:
            xs, ys = zip(*[(c[0], c[1]) for c in p[0]])
            sinirlar.append((ft["properties"]["shapeName"], xs, ys))
    # Samuray arısı katmanı: haberlerden derlenen salım illeri (modele girdi DEĞİL, sadece karar desteği)
    try:
        sal = pd.read_csv("samuray_salim.csv")
        il = il.merge(sal[["il", "samuray_salim", "bakanlik_yogun_13", "kaynak"]], on="il", how="left")
    except FileNotFoundError:
        il["samuray_salim"], il["bakanlik_yogun_13"], il["kaynak"] = 0, 0, None
    il[["samuray_salim", "bakanlik_yogun_13"]] = il[["samuray_salim", "bakanlik_yogun_13"]].fillna(0).astype(int)
    riskli = il["2021-2040_ssp245"] >= 50
    il["oneri"] = "Şimdilik gerek yok"
    il.loc[riskli & (il.samuray_salim == 1), "oneri"] = "Salıma devam"
    il.loc[riskli & (il.samuray_salim == 0), "oneri"] = "Öncelikli aday"
    il.loc[~riskli & (il.samuray_salim == 1), "oneri"] = "İzle / kaynak kaydırılabilir"
    return iz, il, sinirlar

iz, il, sinirlar = yukle()

st.title("Kahverengi kokarca (*Halyomorpha halys*) – iklim uygunluk haritası")
st.caption("Samsung Innovation Campus Yapay Zekâ Kursu · Grup 10 · SDG 15.8, 2.4, 13.1")

with st.sidebar:
    st.header("Ayarlar")
    secim = st.radio("Dönem ve senaryo", list(SENARYO))
    sutun = SENARYO[secim]
    il_sec = st.selectbox("İl seç", sorted(il["il"]))
    salim_goster = st.checkbox("Samuray arısı salım illerini haritada göster", value=True)
    st.markdown("---")
    st.markdown(
        "**Nasıl okunur?** Skor 0–1 arasıdır; iklimin, kokarcanın dünyada yerleştiği "
        "bölgelerin iklimine ne kadar benzediğini gösterir. İl yüzdesi, ildeki ~18 km'lik "
        "karelerden kaçının *uygun* eşiğini geçtiğidir. Gelecek senaryolarında bir kare, "
        "3 iklim modelinden en az 2'si uygun dediğinde uygun sayılır."
    )

sol, sag = st.columns([3, 2])

with sol:
    fig, ax = plt.subplots(figsize=(10, 5))
    for _, xs, ys in sinirlar:
        ax.plot(xs, ys, color="#777777", lw=0.4)
    sc = ax.scatter(iz["lon"], iz["lat"], c=iz[sutun], cmap="YlOrRd", vmin=0, vmax=1, s=14, marker="s", linewidths=0)
    salim_iller = set(il.loc[il.samuray_salim == 1, "il"])
    for ad, xs, ys in sinirlar:
        if salim_goster and ad in salim_iller:         # samuray arısı salım illeri: yeşil çerçeve
            ax.plot(xs, ys, color="#2E8B57", lw=1.3)
        if ad == il_sec:                               # seçilen il: lacivert kalın çerçeve
            ax.plot(xs, ys, color="#1f3b73", lw=2.2)
    ax.set_xlim(25.8, 45); ax.set_ylim(35.7, 42.2); ax.set_aspect(1.25)
    ax.set_xticks([]); ax.set_yticks([]); ax.set_title(secim)
    fig.colorbar(sc, ax=ax, shrink=0.7, label="İklim uygunluk skoru")
    st.pyplot(fig)

with sag:
    r = il[il["il"] == il_sec].iloc[0]
    st.subheader(il_sec)
    st.metric("Bugün uygun alan", f"%{r['bugun']:.0f}")
    st.metric("2021–2040 (SSP2-4.5)", f"%{r['2021-2040_ssp245']:.0f}",
              delta=f"{r['2021-2040_ssp245'] - r['bugun']:+.0f} puan", delta_color="inverse")
    tablo = pd.DataFrame({"Senaryo": list(SENARYO), "Uygun alan (%)": [r[s] for s in SENARYO.values()]})
    st.dataframe(tablo, hide_index=True, use_container_width=True)
    st.markdown(f"**Biyolojik mücadele önerisi:** {r['oneri']}  \n"
                f"Samuray arısı salımı (haberlere göre): {'✅ var' if r['samuray_salim'] else '— haber bulunamadı'}"
                + (f" · [kaynak]({r['kaynak']})" if r['samuray_salim'] and isinstance(r['kaynak'], str) else ""))
    if r["bugun"] >= 50 or r["2021-2040_ssp245"] >= 50:
        st.warning("Öncelikli izleme ili: feromon tuzaklı erken uyarı ağı ve biyolojik mücadele (samuray arısı) planlamasında öne alınabilir.")
    else:
        st.info("İklim uygunluğu düşük-orta. Model bu ili 'güvenli' ilan etmez: sıcak-kuru bölgelerde de kayıtlar var, izleme sürdürülmeli.")

st.subheader("Tüm iller")
goster = il[["il", "kare", "bugun", "2021-2040_ssp245", "2021-2040_ssp585", "2041-2060_ssp245", "2041-2060_ssp585",
             "samuray_salim", "oneri"]].rename(columns={"samuray_salim": "Samuray salımı", "oneri": "Öneri",
    "il": "İl", "kare": "Kare sayısı", "bugun": "Bugün %", "2021-2040_ssp245": "2021–40 SSP2-4.5 %",
    "2021-2040_ssp585": "2021–40 SSP5-8.5 %", "2041-2060_ssp245": "2041–60 SSP2-4.5 %", "2041-2060_ssp585": "2041–60 SSP5-8.5 %"})
st.dataframe(goster.sort_values("Bugün %", ascending=False), hide_index=True, use_container_width=True)

with st.expander("Model ve sınırlılıklar"):
    st.markdown(
        "- **Model:** HistGradientBoosting (gerekirse Rastgele Orman ile ensemble), 8 WorldClim biyoiklim değişkeni, "
        "73 ülkeden 10.536 kokarca kaydı ve 20.000 arka plan noktası. Türkiye verisi eğitimde kullanılmadı; 105 Türkiye kaydı bağımsız test seti.\n"
        "- **Gelecek iklimi:** CMIP6, 3 iklim modeli (ACCESS-CM2, MPI-ESM1-2-HR, IPSL-CM6A-LR), SSP2-4.5 ve SSP5-8.5.\n"
        "- **Sınırlılıklar:** Model yalnızca iklimi kullanır; konukçu bitki, ticaret yolları ve yoğunluk/zarar bilgisi yoktur. "
        "Gerçek 'yokluk' verisi olmadığından skorlar mutlak olasılık değil, göreli uygunluktur. Uzak gelecek projeksiyonları en belirsiz kısımdır.\n"
        "- **Samuray arısı katmanı:** Bakanlık salım illerinin tam listesini yayımlamıyor (2025'te 40 il). Burada il müdürlüğü ve "
        "enstitü haberlerinden doğrulanabilen 21 il gösteriliyor; 'haber bulunamadı' salım yapılmadığı anlamına gelmez. "
        "Bu bilgi modele girdi olarak verilmez, sadece karar desteği içindir."
    )
