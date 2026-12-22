from sklearn.datasets import load_iris
from sklearn.metrics import classification_report, confusion_matrix
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
import pandas as pd

TURLER = ["setosa", "versicolor", "virginica"]


def model_egit(derinlik=3):
    """Veriyi böler ve karar ağacını eğitir."""
    X, y = load_iris(return_X_y=True)
    # %80 eğitim, %20 test
    X_egitim, X_test, y_egitim, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y)
    model = DecisionTreeClassifier(max_depth=derinlik, random_state=42)
    model.fit(X_egitim, y_egitim)
    return model, X_test, y_test


def sonuclari_kaydet(model, X_test, y_test):
    """Test sonuçlarını CSV dosyalarına yazar."""
    tahmin = model.predict(X_test)
    rapor = classification_report(y_test, tahmin, target_names=TURLER, output_dict=True)
    pd.DataFrame(rapor).T.round(3).to_csv("outputs/metrikler.csv")
    matris = confusion_matrix(y_test, tahmin)
    pd.DataFrame(matris, index=TURLER, columns=TURLER).to_csv("outputs/karisiklik_matrisi.csv")


# Dosya doğrudan çalıştırılırsa çıktıları üretir
if __name__ == "__main__":
    model, X_test, y_test = model_egit()
    sonuclari_kaydet(model, X_test, y_test)
    print(pd.read_csv("outputs/metrikler.csv"))
