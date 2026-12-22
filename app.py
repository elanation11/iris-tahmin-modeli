import streamlit as st
from model import model_egit, TURLER

st.title("İris Çiçeği Tür Tahmini")
st.write("Çiçeğin ölçülerini gir, model türünü tahmin etsin.")

model, _, _ = model_egit()

# Girdi formu
with st.form("olculer"):
    canak_boy = st.slider("Çanak yaprak uzunluğu (cm)", 4.0, 8.0, 5.8)
    canak_en = st.slider("Çanak yaprak genişliği (cm)", 2.0, 4.5, 3.0)
    tac_boy = st.slider("Taç yaprak uzunluğu (cm)", 1.0, 7.0, 4.3)
    tac_en = st.slider("Taç yaprak genişliği (cm)", 0.1, 2.5, 1.3)
    gonder = st.form_submit_button("Tahmin et")

# Tahmin ve açıklama
if gonder:
    olculer = [[canak_boy, canak_en, tac_boy, tac_en]]
    sinif = model.predict(olculer)[0]
    olasilik = model.predict_proba(olculer)[0][sinif]
    st.success(f"Tahmin: Iris {TURLER[sinif]}")
    st.write(f"Karar ağacı, bu ölçülere benzeyen eğitim örneklerinin %{olasilik * 100:.0f} kadarının bu türden olduğunu gördü.")
