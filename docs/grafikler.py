import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
import os

# Bordo & Altın Kurumsal Tema
BORDO = "#6B0F1A"
KOYU_BORDO = "#3D0810"
ACIK_BORDO = "#9E2A38"
ALTIN = "#D4AF37"
KREM = "#FAF6F0"
GRI = "#555555"

def _stil_uygula(ax, baslik, alt_baslik=None, x_etiket="", y_etiket=""):
    ax.set_facecolor(KREM)
    ax.figure.set_facecolor("#FFFFFF")
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.spines["left"].set_color("#CCCCCC")
    ax.spines["bottom"].set_color("#CCCCCC")
    ax.grid(axis="y", linestyle="--", alpha=0.4, color="#BBBBBB")
    ax.set_axisbelow(True)

    if alt_baslik:
        ax.set_title(f"{baslik}\n", color=KOYU_BORDO, fontsize=13, fontweight="bold", loc="left")
        ax.text(0, 1.02, alt_baslik, transform=ax.transAxes, color=GRI, fontsize=9.5)
    else:
        ax.set_title(baslik, color=KOYU_BORDO, fontsize=13, fontweight="bold", loc="left", pad=12)

    ax.set_xlabel(x_etiket, color=KOYU_BORDO, fontsize=10, fontweight="bold", labelpad=8)
    ax.set_ylabel(y_etiket, color=KOYU_BORDO, fontsize=10, fontweight="bold", labelpad=8)

def grafikleri_ciz(df, kayit_klasoru="macrocenter_proje/docs"):
    os.makedirs(kayit_klasoru, exist_ok=True)
    sns.set_theme(style="white")

    # 1. Aylara Göre Ortalama Fiyat Trendi (Çizgi + Alan + Değer Noktaları)
    aylik = df.groupby("ay")["fiyat"].mean()
    fig, ax = plt.subplots(figsize=(11, 4.8))
    ax.plot(aylik.index, aylik.values, color=BORDO, linewidth=2.5, marker="o", markersize=6, markerfacecolor=ALTIN, markeredgecolor=BORDO)
    ax.fill_between(aylik.index, aylik.values, color=BORDO, alpha=0.12)

    # İlk, orta ve son noktalara değer etiketi ekle
    for i in [0, len(aylik)//2, len(aylik)-1]:
        ax.annotate(f"{aylik.values[i]:.1f} ₺", (aylik.index[i], aylik.values[i]),
                    textcoords="offset points", xytext=(0, 10), ha="center",
                    fontsize=8.5, fontweight="bold", color=KOYU_BORDO)

    _stil_uygula(ax, "Aylara Göre Ortalama Ürün Fiyat Trendi",
                 "Türkiye Market Fiyat Paneli (2024–2026) — Genel fiyat artış eğilimi",
                 "Ay", "Ortalama Fiyat (₺)")
    plt.xticks(rotation=45, ha="right", fontsize=8.5)
    plt.tight_layout()
    plt.savefig(f"{kayit_klasoru}/1_aylik_fiyat_trendi.png", dpi=300, bbox_inches="tight")
    plt.show()

    # 2. Fiyat Dağılımı (Histogram + Ortalama & Medyan Çizgisi)
    sinir = df["fiyat"].quantile(0.98)
    temiz_fiyat = df[df["fiyat"] <= sinir]["fiyat"]
    ort = df["fiyat"].mean()
    med = df["fiyat"].median()

    fig, ax = plt.subplots(figsize=(9, 4.5))
    sns.histplot(temiz_fiyat, bins=35, color=BORDO, edgecolor="#FFFFFF", alpha=0.88, ax=ax)
    ax.axvline(ort, color=ALTIN, linestyle="--", linewidth=2, label=f"Ortalama: {ort:.1f} ₺")
    ax.axvline(med, color=KOYU_BORDO, linestyle=":", linewidth=2, label=f"Medyan: {med:.1f} ₺")
    ax.legend(frameon=True, facecolor="#FFFFFF", edgecolor="#CCCCCC")

    _stil_uygula(ax, "Ürün Fiyat Dağılımı ve Merkezi Eğilim",
                 "Aşırı uç değerler (%2) hariç bırakılarak net dağılım gösterilmiştir",
                 "Fiyat (₺)", "Ürün Kayıt Sayısı")
    plt.tight_layout()
    plt.savefig(f"{kayit_klasoru}/2_fiyat_dagilimi.png", dpi=300, bbox_inches="tight")
    plt.show()

    # 3. Marketlere Göre Ortalama Fiyat (Değer Etiketli Yatay Çubuk)
    market_ort = df.groupby("market")["fiyat"].mean().sort_values()
    renkler = [ALTIN if "migros" in str(m).lower() or "macro" in str(m).lower() else BORDO for m in market_ort.index]

    fig, ax = plt.subplots(figsize=(9, 4.5))
    bars = ax.barh(market_ort.index, market_ort.values, color=renkler, edgecolor=KOYU_BORDO, linewidth=0.6)
    for bar in bars:
        w = bar.get_width()
        ax.text(w + 1, bar.get_y() + bar.get_height()/2, f"{w:.1f} ₺",
                va="center", ha="left", fontsize=9, fontweight="bold", color=KOYU_BORDO)

    _stil_uygula(ax, "Market Zincirlerine Göre Ortalama Fiyat Karşılaştırması",
                 "Migros/Macro grubu altın renkle vurgulanmıştır (varsa)",
                 "Ortalama Fiyat (₺)", "")
    ax.grid(axis="x", linestyle="--", alpha=0.4, color="#BBBBBB")
    ax.grid(axis="y", visible=False)
    plt.tight_layout()
    plt.savefig(f"{kayit_klasoru}/3_market_karsilastirma.png", dpi=300, bbox_inches="tight")
    plt.show()

    # 4. İndirim Oranı ve Fiyat İlişkisi (Sadece İndirimli Ürünler)
    indirimli = df[df["indirim_yuzde"] > 0]
    ornek = indirimli.sample(min(2500, len(indirimli)), random_state=42)

    fig, ax = plt.subplots(figsize=(9, 4.5))
    scatter = ax.scatter(ornek["fiyat"], ornek["indirim_yuzde"],
                         c=ornek["indirim_yuzde"], cmap="YlOrRd",
                         edgecolors=KOYU_BORDO, linewidths=0.3, alpha=0.65, s=30)
    cbar = plt.colorbar(scatter, ax=ax)
    cbar.set_label("İndirim (%)", color=KOYU_BORDO, fontweight="bold")

    _stil_uygula(ax, "İndirimli Ürünlerde Fiyat ve İndirim Oranı İlişkisi",
                 f"Toplam {len(indirimli):,} indirimli kayıt içinden rastgele 2.500 örnek",
                 "Satış Fiyatı (₺)", "İndirim Oranı (%)")
    ax.set_xlim(0, ornek["fiyat"].quantile(0.98))
    plt.tight_layout()
    plt.savefig(f"{kayit_klasoru}/4_fiyat_indirim_iliskisi.png", dpi=300, bbox_inches="tight")
    plt.show()

    # 5. En Çok Kayıt Bulunan İlk 10 Kategori (Değer Etiketli)
    kat_top10 = df["kategori"].value_counts().head(10).sort_values()
    fig, ax = plt.subplots(figsize=(9, 5))
    bars = ax.barh(kat_top10.index, kat_top10.values, color=ACIK_BORDO, edgecolor=KOYU_BORDO, linewidth=0.5)
    for bar in bars:
        w = bar.get_width()
        ax.text(w + (kat_top10.max()*0.01), bar.get_y() + bar.get_height()/2, f"{int(w):,}",
                va="center", ha="left", fontsize=9, fontweight="bold", color=KOYU_BORDO)

    _stil_uygula(ax, "En Çok Ürün Kaydı Bulunan İlk 10 Kategori",
                 "Veri setindeki toplam ürün çeşitliliğinin kategori bazlı dağılımı",
                 "Kayıt Sayısı", "")
    ax.grid(axis="x", linestyle="--", alpha=0.4, color="#BBBBBB")
    ax.grid(axis="y", visible=False)
    plt.tight_layout()
    plt.savefig(f"{kayit_klasoru}/5_kategori_dagilimi.png", dpi=300, bbox_inches="tight")
    plt.show()

    print(f"\nHarika! 5 adet 300 DPI grafik '{kayit_klasoru}' klasörüne kaydedildi.")
     
