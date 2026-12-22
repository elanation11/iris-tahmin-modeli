# Akış şeması
```mermaid
flowchart TD
A[Iris verisini yükle] --> B[Eğitim %80 / Test %20] --> C[Karar ağacını eğit]
C --> D[Test et, metrikleri CSV'ye kaydet]
C --> E[Kullanıcı ölçüleri girer] --> F[Model tahmin eder] --> G[Tür ve açıklama gösterilir]
```
