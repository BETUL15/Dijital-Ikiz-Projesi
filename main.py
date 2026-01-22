import streamlit as st
import pandas as pd
import time
import random
from datetime import datetime

# Sayfa yapılandırması
st.set_page_config(page_title="TwinCare Dijital İkiz", layout="wide")
st.title("🏥 TwinCare: Dijital İkiz Karar Destek Sistemi")
st.write("Öğretmenimle hazırladığımız IoT tabanlı hemşirelik projesi prototipi.")

# Veri akışı için sütunlar
col1, col2 = st.columns([1, 2])

with col1:
    st.header("👤 Hasta Durumu")
    bilgi_alani = st.empty()

with col2:
    st.header("📊 Nabız Takibi")
    grafik_alani = st.empty()

# Geçmiş veriyi saklamak için
if 'gecmis' not in st.session_state:
    st.session_state.gecmis = pd.DataFrame(columns=["Zaman", "Nabız"])

# Canlı Simülasyon Döngüsü
while True:
    nabiz = random.randint(62, 108)
    hareket_yok = random.choice([20, 45, 135]) # 120 dakikayı aşan durum simülasyonu
    su_an = datetime.now().strftime("%H:%M:%S")

    # Karar Destek Mantığı (NANDA Entegrasyonu)
    durum_rengi = "green"
    mesaj = "✅ Durum Stabil. Rutin bakıma devam."
    uyari_tipi = "success"

    if hareket_yok > 120:
        durum_rengi = "red"
        mesaj = "🚨 NANDA: Deri Bütünlüğünde Bozulma Riski! NIC: Pozisyon değişimi gerekli."
        uyari_tipi = "error"
    elif nabiz > 100:
        durum_rengi = "orange"
        mesaj = "⚠️ Nabız Yüksek: Dinlenme ve vital takibi önerilir."
        uyari_tipi = "warning"

    # Arayüzü Güncelle
    with bilgi_alani.container():
        st.metric("Anlık Nabız", f"{nabiz} bpm")
        st.metric("Hareketsizlik", f"{hareket_yok} dk")
        st.divider()
        if uyari_tipi == "success": st.success(mesaj)
        elif uyari_tipi == "warning": st.warning(mesaj)
        else: st.error(mesaj)

    # Grafiği Güncelle
    yeni_veri = pd.DataFrame({"Zaman": [su_an], "Nabız": [nabiz]})
    st.session_state.gecmis = pd.concat([st.session_state.gecmis, yeni_veri]).tail(15)
    grafik_alani.line_chart(st.session_state.gecmis.set_index("Zaman"))

    time.sleep(3) # 3 saniyede bir veriyi yeniler
