# 🎵 Spotify Veri Analizi

Python, Pandas, SQL ve Power BI kullanılarak 89.740 Spotify şarkısı üzerinde yapılan kapsamlı müzik veri analizi projesi.

---

## 📊 Power BI Dashboard

### Genel Bakış
![Genel Bakış](gorseller/genel_bakis.png)

### Tür Analizi
![Tür Analizi](gorseller/tur_analizi.png)

### Sanatçı Analizi
![Sanatçı Analizi](gorseller/sanatci_analizi.png)

---

## 📁 Proje Yapısı

```
spotify_analiz/
├── data/
│   └── dataset.csv
├── PowerBI/
│   └── spotify_analiz.pbit
├── gorseller/
│   ├── en_populer_sarkilar.png
│   ├── tur_populerlik.png
│   ├── dans_populerlik.png
│   ├── genel_bakis.png
│   ├── tur_analizi.png
│   └── sanatci_analizi.png
├── main.py          # Veri yükleme & temizleme
├── analiz.py        # Analiz soruları & hesaplamalar
├── gorseller.py     # Matplotlib grafikleri
├── sql.py    # SQL sorguları
└── README.md
```

---

## 🔍 Proje Hakkında

Kaggle'dan alınan Spotify dataset'i üzerinde 89.740 şarkı, 113 müzik türü ve 31.432 sanatçı analiz edilmiştir.

**Veri Seti:** [Spotify Tracks Dataset](https://www.kaggle.com/datasets/maharshipandya/-spotify-tracks-dataset)

**Veri Seti Özellikleri:**
- 113.999 ham kayıt → 89.740 temizlenmiş kayıt
- 21 özellik — popülerlik, enerji, dans edilebilirlik, tempo vb.
- 114 farklı müzik türü

---

## 📈 Temel Bulgular

| Metrik | Değer |
|--------|-------|
| Toplam Şarkı | 89.741 |
| Toplam Tür | 114 |
| Toplam Sanatçı | 31.432 |
| Ortalama Popülerlik | 33 / 100 |

### 🏆 En Popüler Şarkılar
| Şarkı | Sanatçı | Popülerlik |
|-------|---------|------------|
| Unholy (feat. Kim Petras) | Sam Smith & Kim Petras | 100 |
| Quevedo: Bzrp Music Sessions | Bizarrap & Quevedo | 99 |
| I'm Good (Blue) | David Guetta & Bebe Rexha | 98 |

### 🎭 Tür Analizleri
| Kategori | Tür |
|----------|-----|
| En Popüler Tür | K-Pop (59.42) |
| En Enerjik Tür | Death Metal (0.932) |
| En Dans Edilebilir Tür | Kids |
| En Neşeli Tür | Salsa |
| En Uzun Şarkılar | Detroit Techno (6.2 dk) |

### 🎤 Sanatçı Analizleri
| Kategori | Sanatçı |
|----------|---------|
| En Çok Şarkı | George Jones (260 şarkı) |
| En Popüler Sanatçı | Sam Smith & Kim Petras |
| En Yüksek Ortalama | BTS (67.89) |

### 💡 İlginç Bulgular
- Şarkıların **%89.74'ü** explicit içerik barındırmıyor
- **Explicit şarkılar** daha popüler — ortalama 36.89 vs 32.85
- Popülerlik arttıkça **dans edilebilirlik artıyor** (0.54 → 0.64)
- 89.740 şarkının büyük çoğunluğu **0-10 popülerlik** aralığında

---

## 🛠️ Kullanılan Teknolojiler

- **Python 3.12**
- **Pandas** — Veri temizleme & analiz
- **NumPy** — Sayısal hesaplama
- **Matplotlib & Seaborn** — Görselleştirme
- **SQLite** — Veri sorgulama
- **Power BI** — 3 sayfalık interaktif dashboard

---

## 🚀 Kurulum

```bash
pip install pandas numpy matplotlib seaborn
```

```python
python main.py       # Veriyi temizler
python analiz.py     # Analizleri çalıştırır
python gorseller.py  # Grafikleri oluşturur
python sql_analiz.py # SQL sorgularını çalıştırır
```

---

## 👤 Geliştirici

**Adem Karpuz** — [github.com/Ademnj](https://github.com/Ademnj) | [linkedin.com/in/ademkzj](https://linkedin.com/in/ademkzj)
