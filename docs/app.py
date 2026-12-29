from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
import streamlit as st

import grafikler

# Sayfa ayarları
st.set_page_config(
    page_title="Macrocenter Fiyat Analizi",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Bordo tema ve kart görünümü için hafif CSS dokunuşu
st.markdown(
    """
    <style>
        h1, h2, h3 { color: #7A0026; }
        div[data-testid="stMetric"] {
            background-color: #FAF4F6;
            border-left: 4px solid #7A0026;
            padding: 12px 16px;
            border-radius: 8px;
        }
        div[data-testid="stMetricValue"] { color: #5C001D; }
    </style>
    """,
    unsafe_allow_html=True,
)

# Colab'da CSV, app.py'nin yanındadır; tarayıcıda (stlite) çalışma klasörüne bağlanır
KLASOR = Path(__file__).parent if "__file__" in globals() else Path(".")
CSV = KLASOR / "turkish_grocery_prices.csv"


@st.cache_data
def veri_yukle():
    """CSV'yi bir kez okur; sonuç önbellekte (cache) tutulur."""
    df = pd.read_csv(CSV)
    # Tarih sütununun adı farklıysa burayı güncelleyebilirsin (ör. "date" / "tarih")
    for col in ["date", "tarih"]:
        if col in df.columns:
            df[col] = pd.to_datetime(df[col], errors="coerce")
    return df


def goster(fig):
    """Grafiği ekrana basar ve belleği boşaltır."""
    st.pyplot(fig)
    plt.close(fig)


tum = veri_yukle()

st.title("Macrocenter Market Fiyat Analizi")
st.caption("VBA207 Veri Bilimi ve Uygulama Araçları · Veri: Turkish Grocery Prices (Kaggle)")

# ---- Kenar çubuğu: kullanıcının değiştirebildiği filtreler ----
st.sidebar.header("Filtreler")
df = tum.copy()

# Kategori filtresi (sütun adını kendi CSV'ne göre uyarlayabilirsin)
if "category" in tum.columns:
    kategoriler = ["Tümü"] + sorted(tum["category"].dropna().unique().tolist())
    secili_kategori = st.sidebar.selectbox("Kategori", kategoriler)
    if secili_kategori != "Tümü":
        df = df[df["category"] == secili_kategori]

# Market / Mağaza filtresi
if "store" in tum.columns:
    marketler = ["Tümü"] + sorted(tum["store"].dropna().unique().tolist())
    secili_market = st.sidebar.selectbox("Market / Zincir", marketler)
    if secili_market != "Tümü":
        df = df[df["store"] == secili_market]

# Şehir filtresi
if "city" in tum.columns:
    sehirler = ["Tümü"] + sorted(tum["city"].dropna().unique().tolist())
    secili_sehir = st.sidebar.selectbox("Şehir", sehirler)
    if secili_sehir != "Tümü":
        df = df[df["city"] == secili_sehir]

if df.empty:
    st.warning("Bu filtrelerle eşleşen veri yok. Lütfen filtreleri gevşetin.")
    st.stop()

# ---- Özet kartları ----
m = grafikler.ozet_metrikler(df)
k1, k2, k3, k4 = st.columns(4)
k1.metric("Toplam kayıt", f"{m['toplam']:,}".replace(",", "."))
k2.metric("Ortalama fiyat", f"{m['ort_fiyat']:.2f} ₺")
k3.metric("En yüksek fiyat", f"{m['en_yuksek']:.2f} ₺")
k4.metric("En düşük fiyat", f"{m['en_dusuk']:.2f} ₺")

# ---- Sekmeler ----
sek1, sek2, sek3 = st.tabs(["Fiyat Trendleri", "Kategori ve Dağılımlar", "Veri Tablosu"])

with sek1:
    goster(grafikler.grafik_aylik_fiyat(df))

with sek2:
    sol, sag = st.columns(2)
    with sol:
        goster(grafikler.grafik_kategori_dagilim(df))
    with sag:
        goster(grafikler.grafik_fiyat_dagilim(df))
    goster(grafikler.grafik_market_karsilastirma(df))

with sek3:
    st.subheader("Filtrelenmiş Veri Örneği (İlk 50 Satır)")
    st.dataframe(df.head(50), use_container_width=True)

st.divider()
st.caption(
    "Fenerbahçe Üniversitesi · Veri Bilimi ve Analitiği (VBA207) final projesi kapsamında hazırlanmıştır."
)
