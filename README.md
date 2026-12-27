# Macrocenter Veri Analizi Projesi (VBA207)

Bu proje, **Fenerbahçe Üniversitesi – Veri Bilimi ve Analitiği** bölümü **VBA207 (Veri Bilimi Uygulama Araçları)** dersi final projesi kapsamında hazırlanmıştır. Türkiye market fiyat verileri üzerinden veri çekme, temizleme, keşifsel veri analizi (EDA) ve bordo–altın temalı veri görselleştirme adımlarını modüler bir yapıda içerir.

## Proje İçeriği ve Dosya Yapısı

* **`projefinal.ipynb`**: Tüm veri çekme, temizleme, keşifsel analiz ve grafik çizim adımlarının çalıştırıldığı ana Google Colab not defteri.
* **`macrocenter_proje/veri.py`**: Ham veriyi okuyup eksik değerleri temizleyen, sütun adlarını Türkçeleştiren, fiyat sınıfları (`< 50 TL`, `50-150 TL`, `150-300 TL`, `300+ TL`) ve `ay` sütunu türeten modül.
* **`macrocenter_proje/docs/grafikler.py`**: Bordo (`#6B0F1A`) ve altın (`#D4AF37`) kurumsal renk paletiyle 300 DPI çözünürlükte grafik üreten görselleştirme modülü.
* **`macrocenter_proje/docs/market_temiz.csv`**: Analize hazır hale getirilmiş temiz veri seti.
* **`macrocenter_proje/docs/*.png`**: Üretilen yüksek çözünürlüklü 5 adet analiz grafiği.

## Veri Seti

* **Kaynak:** Kaggle – *Turkish Grocery Price Panel Synthetic (2024–2026)* (`sezginkaraglle/turkish-grocery-price-panel-synthetic-20242026`)
* **Yöntem:** `kagglehub` kütüphanesi ile doğrudan kod üzerinden çekilmiştir.
* **Kapsam:** 223.080 satır, 22 sütun (tarih, market zinciri, ürün adı, marka, kategori, liste fiyatı, satış fiyatı ve indirim oranı bilgileri).

## Üretilen Grafikler

1. **Aylara Göre Ortalama Ürün Fiyat Trendi** (`1_aylik_fiyat_trendi.png`)
2. **Ürün Fiyat Dağılımı ve Merkezi Eğilim** (`2_fiyat_dagilimi.png`)
3. **Market Zincirlerine Göre Ortalama Fiyat Karşılaştırması** (`3_market_karsilastirma.png`)
4. **İndirimli Ürünlerde Fiyat ve İndirim Oranı İlişkisi** (`4_fiyat_indirim_iliskisi.png`)
5. **En Çok Ürün Kaydı Bulunan İlk 10 Kategori** (`5_kategori_dagilimi.png`)

## Kullanılan Teknolojiler

* **Python** (`pandas`, `numpy`, `matplotlib`, `seaborn`, `kagglehub`)
* **Google Colab**
* **GitHub**

## Hazırlayan

* **Zeynep Yağmur Ağgül** – Fenerbahçe Üniversitesi, Veri Bilimi ve Analitiği
