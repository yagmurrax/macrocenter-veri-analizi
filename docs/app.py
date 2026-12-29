from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
import streamlit as st

import grafikler

st.set_page_config(page_title="Macrocenter Fiyat Analizi", layout="wide")

# Bordo & Altın kurumsal kart teması
st.markdown(
    """
    <style>
        h1, h2, h3 { color: #6B0F1A; }
        div[data-testid="stMetric"] {
            background-color: #FAF6F0;
            border-left: 4px solid #6B0F1A;
            padding: 12px 16px;
            border-radius: 8px;
        }
        div[data-testid="stMetricValue"] { color: #3D0810; }
    </style>
    """,
    unsafe_allow_html=True,
)

# Colab'da CSV, app.py'nin yanındadır; tarayıcıda (stlite) çalışma klasörüne bağlanır
KLASOR = Path(__file__).parent if "__file__" in globals() else Path(".")
csv_listesi = list(KLASOR.glob("*.csv"))
if not csv_listesi:
  st.error(
      "docs klasöründe .csv veri dosyası bulunamadı. Lütfen veri setinizi"
      " docs/ içine yükleyin."
  )
  st.stop()
CSV = csv_listesi[0]


@st.cache_data
def veri_yukle(dosya_yolu):
  """CSV'yi bir kez okur; sonuç önbellekte (cache) tutulur."""
  return pd.read_csv(dosya_yolu)


def goster(fig):
  """Grafiği ekrana basar ve belleği boşaltır."""
  st.pyplot(fig)
  plt.close(fig)


tum = veri_yukle(CSV)

st.title("Macrocenter Market Fiyat Analizi")
st.caption(
    "VBA207 Veri Bilimi ve Uygulama Araçları · Veri: Türkiye Market Fiyat"
    " Paneli (2024–2026)"
)

# ---- Kenar çubuğu: kullanıcının değiştirebildiği filtreler ----
st.sidebar.header("Filtreler")

kategoriler = ["Tümü"] + sorted(tum["kategori"].dropna().unique().tolist())
secili_kategori = st.sidebar.selectbox("Kategori", kategoriler)

marketler = ["Tümü"] + sorted(tum["market"].dropna().unique().tolist())
secili_market = st.sidebar.selectbox("Market / Zincir", marketler)

sadece_indirimli = st.sidebar.checkbox(
    "Sadece indirimli ürünleri göster", value=False
)

df = tum.copy()
if secili_kategori != "Tümü":
  df = df[df["kategori"] == secili_kategori]
if secili_market != "Tümü":
  df = df[df["market"] == secili_market]
if sadece_indirimli and "indirim_yuzde" in df.columns:
  df = df[df["indirim_yuzde"] > 0]

if df.empty:
  st.warning("Bu filtrelerle eşleşen ürün yok. Filtreleri gevşetin.")
  st.stop()

# ---- Özet kartları ----
m = grafikler.ozet_metrikler(df)
k1, k2, k3, k4 = st.columns(4)
k1.metric("Toplam kayıt", grafikler.sayi_tr(m["toplam"]))
k2.metric("Ortalama fiyat", f"{m['ort_fiyat']:.2f} ₺")
k3.metric("En yüksek fiyat", f"{m['en_yuksek']:.2f} ₺")
k4.metric("Ortalama indirim", f"%{m['ort_indirim']:.1f}")

# ---- Sekmeler (5 grafiğin tamamı) ----
sek1, sek2, sek3 = st.tabs(
    ["Fiyat Trendi ve Dağılım", "Market ve İndirim Analizi", "Veri Tablosu"]
)

with sek1:
  goster(grafikler.grafik_aylik_fiyat(df))
  goster(grafikler.grafik_fiyat_dagilimi(df))

with sek2:
  sol, sag = st.columns(2)
  with sol:
    goster(grafikler.grafik_market_karsilastirma(df))
  with sag:
    goster(grafikler.grafik_kategori_dagilim(df))
  goster(grafikler.grafik_fiyat_indirim(df))

with sek3:
  st.dataframe(df.head(50), use_container_width=True)

st.divider()
st.caption(
    "Fenerbahçe Üniversitesi · Veri Bilimi ve Analitiği (VBA207) final projesi"
    " kapsamında hazırlanmıştır."
)
