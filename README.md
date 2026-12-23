# İris Çiçeği Tür Tahmini
**Problem:** Yaprak ölçülerinden iris çiçeğinin türünü tahmin etmek.

Canlı uygulama: https://iristahmin.streamlit.app

## Veri
Iris veri seti (150 örnek, 3 tür, CC BY 4.0), scikit-learn içinde hazır gelir.
https://archive.ics.uci.edu/dataset/53/iris

## Çalıştırma
    python -m pip install -r requirements.txt
    python model.py
    python -m streamlit run app.py

## Sonuçlar (test verisi)
| Sınıf | Precision | Recall | F1 | Örnek |
|---|---|---|---|---|
| setosa | 1.0 | 1.0 | 1.0 | 10 |
| versicolor | 1.0 | 0.9 | 0.947 | 10 |
| virginica | 0.909 | 1.0 | 0.952 | 10 |

Çıktılar: `outputs/`. Akış şeması: `docs/akis_semasi.md`.

## Sınırlılıklar
1. Veri seti küçük (150 örnek), test seti yalnızca 30 örnek.
2. Yalnızca 3 iris türünü tanır; başka bir çiçek için de bu üçünden birini söyler.
3. Fotoğraf değil, elle girilen ölçü ister.
4. Tek bir eğitim/test bölmesi kullanıldı; sonuç bölmeye göre değişebilir.

## Resmî kaynaklar (erişim: 23.12.2026)
- https://docs.streamlit.io/deploy/streamlit-community-cloud
- https://scikit-learn.org/stable/
- https://pandas.pydata.org/docs/
