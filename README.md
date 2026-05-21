# PUBG Finish Placement Prediction — Regression

A machine learning regression project that predicts a PUBG player's percentile finish placement (`winPlacePerc`) based on in-game statistics, with a Streamlit web application for real-time predictions.

> **Important:** `train_V2.csv` (629 MB) and `test_V2.csv` (261 MB) are excluded from this repo due to GitHub's 100 MB per-file limit. Download the full dataset from Kaggle and run the notebook to retrain the model. A 2.6 MB training sample (`sample_train.csv`) is included for reference.

---

## English

### About

This project trains a Random Forest regression model on PUBG match statistics to predict each player's finish percentile — `winPlacePerc` (0 = last, 1 = winner). Features include in-game performance metrics such as kills, damage dealt, distance traveled, items boosted, and heals used. A saved model is served through a Streamlit web app for interactive predictions.

### Features

- Regression: predicts `winPlacePerc` (0.0 – 1.0)
- Input features: kills, walkDistance, rideDistance, damageDealt, boosts, heals, weaponsAcquired, and more
- Random Forest regressor (`model.pkl`, 64 MB)
- Sample training data included (`sample_train.csv`, 2.6 MB)
- Streamlit web app for player-level finish prediction

### Dataset

**Source:** [Kaggle — PUBG Finish Placement Prediction](https://www.kaggle.com/c/pubg-finish-placement-prediction)

| File | Size | Status |
|---|---|---|
| `sample_train.csv` | 2.59 MB | ✅ Included (sample) |
| `sample_submission_V2.csv` | 31.36 MB | ✅ Included |
| `train_V2.csv` | 629 MB | ❌ Excluded (exceeds GitHub limit) |
| `test_V2.csv` | 261 MB | ❌ Excluded (exceeds GitHub limit) |

> Download `train_V2.csv` and `test_V2.csv` from Kaggle before running the notebook.

### Model Architecture / Tech Stack

```
PUBG Match Statistics (player in-game metrics)
→ Feature Engineering + Preprocessing
→ Random Forest Regressor
→ winPlacePerc (0.0 – 1.0)
```

**Tech Stack:** Python · scikit-learn · pandas · NumPy · joblib · Streamlit

### How to Run

**1. Download dataset from Kaggle**
```bash
kaggle competitions download -c pubg-finish-placement-prediction
```

**2. Install dependencies**
```bash
pip install -r requirements.txt
```

**3. Train the model**
```bash
jupyter notebook pubg_finish_prediction.ipynb
```

**4. Launch the Streamlit app**
```bash
streamlit run app.py
```

### Requirements

```
pandas
numpy
scikit-learn
streamlit
joblib
```

---

## Türkçe

### Hakkında

Bu proje, PUBG maç istatistiklerine dayalı olarak her oyuncunun bitiş yüzdesi — `winPlacePerc` (0 = sonuncu, 1 = kazanan) — tahmin etmek için Rastgele Orman regresyon modeli eğitir. Özellikler arasında öldürmeler, verilen hasar, kat edilen mesafe, güçlendiriciler ve iyileştirmeler gibi oyun içi performans metrikleri yer alır.

> **Önemli:** `train_V2.csv` (629 MB) ve `test_V2.csv` (261 MB), GitHub'ın dosya başına 100 MB sınırı nedeniyle bu repodan hariç tutulmuştur. Tam veri setini Kaggle'dan indirin ve modeli yeniden eğitmek için notebook'u çalıştırın. Referans için 2,6 MB'lık bir eğitim örneği (`sample_train.csv`) dahil edilmiştir.

### Özellikler

- Regresyon: `winPlacePerc` tahmini (0,0 – 1,0)
- Giriş özellikleri: öldürmeler, yürüyüş mesafesi, araç mesafesi, verilen hasar, güçlendiriciler, iyileştirmeler, edinilen silahlar ve daha fazlası
- Rastgele Orman regresörü (`model.pkl`, 64 MB)
- Örnek eğitim verisi dahil (`sample_train.csv`, 2,6 MB)
- Oyuncu düzeyinde bitiş tahmini için Streamlit web uygulaması

### Veri Seti

**Kaynak:** [Kaggle — PUBG Bitiş Yeri Tahmini](https://www.kaggle.com/c/pubg-finish-placement-prediction)

| Dosya | Boyut | Durum |
|---|---|---|
| `sample_train.csv` | 2,59 MB | ✅ Dahil (örnek) |
| `sample_submission_V2.csv` | 31,36 MB | ✅ Dahil |
| `train_V2.csv` | 629 MB | ❌ Hariç tutuldu (GitHub limitini aşıyor) |
| `test_V2.csv` | 261 MB | ❌ Hariç tutuldu (GitHub limitini aşıyor) |

> Notebook'u çalıştırmadan önce `train_V2.csv` ve `test_V2.csv` dosyalarını Kaggle'dan indirin.

### Model Mimarisi / Teknoloji Yığını

```
PUBG Maç İstatistikleri (oyuncu oyun içi metrikleri)
→ Özellik Mühendisliği + Ön İşleme
→ Rastgele Orman Regresörü
→ winPlacePerc (0,0 – 1,0)
```

**Teknoloji Yığını:** Python · scikit-learn · pandas · NumPy · joblib · Streamlit

### Nasıl Çalıştırılır

**1. Kaggle'dan veri setini indirin**
```bash
kaggle competitions download -c pubg-finish-placement-prediction
```

**2. Bağımlılıkları yükleyin**
```bash
pip install -r requirements.txt
```

**3. Modeli eğitin**
```bash
jupyter notebook pubg_finish_prediction.ipynb
```

**4. Streamlit uygulamasını başlatın**
```bash
streamlit run app.py
```

### Gereksinimler

```
pandas
numpy
scikit-learn
streamlit
joblib
```
