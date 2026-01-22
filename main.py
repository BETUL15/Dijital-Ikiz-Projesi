import streamlit as st
import pandas as pd
import time
import random
from datetime import datetime

# --- SAYFA AYARLARI ---
st.set_page_config(page_title="TwinCare Dijital İkiz", layout="wide")
st.title("🏥 TwinCare: Evde Bakım Dijital İkiz Karar Destek Sistemi")

# --- SİMÜLE EDİLMİŞ VERİ FONKSİYONU ---
def get_sensor_data():
    return {
        "timestamp": datetime.now().strftime("%H:%M:%S"),
        "heart_rate": random.randint(55, 115),
        "humidity": random.randint(30, 80),
        "inactivity_min": random.choice([10, 30, 130, 150]) # Bazen sınırı aşsın
    }

# --- DASHBOARD ARAYÜZÜ ---
col1, col2 = st.columns([1, 2])

with col1:
    st.header("👤 Hasta Dijital Kopyası")
    placeholder = st.empty() # Canlı veri için yer tutucu

with col2:
    st.header("📊 Klinik Seyir ve Analiz")
    chart_placeholder = st.empty()

# Veri saklamak için bir liste (Grafik için)
if 'history' not in st.session_state:
    st.session_state.history = pd.DataFrame(columns=["timestamp", "heart_rate"])

# --- ANA DÖNGÜ ---
while True:
    data = get_sensor_data()
    
    # Dijital İkiz Mantığı (NANDA Entegrasyonu)
    status_color = "🟢 Stabil"
    alert_msg = "Sistem Normal: Rutin takip devam ediyor."
    bg_color = "#e6fffa" # Yeşil arka plan

    if data["inactivity_min"] > 120:
        status_color = "🔴 ACİL - RİSK YÜKSEK"
        alert_msg = "⚠️ NANDA: Deri Bütünlüğünde Bozulma Riski! NIC: Pozisyon değiştirme önerilir."
        bg_color = "#fff5f5" # Kırmızı arka plan
    elif data["heart_rate"] > 100 or data["heart_rate"] < 60:
        status_color = "🟡 RİSKLİ"
        alert_msg = "⚠️ NANDA: Kardiyak Çıktıda Azalma Riski. Nabız kontrolü önerilir."
        bg_color = "#fffaf0" # Sarı arka plan

    # Sol Paneli Güncelle (Trafik Işığı)
    with placeholder.container():
        st.markdown(f"""
            <div style="padding:20px; border-radius:10px; background-color:{bg_color}; border: 2px solid #ddd;">
                <h3>Durum: {status_color}</h3>
                <p><b>Nabız:</b> {data['heart_rate']} bpm</p>
                <p><b>Oda Nemi:</b> %{data['humidity']}</p>
                <p><b>Hareketsizlik Süresi:</b> {data['inactivity_min']} dakika</p>
                <hr>
                <p><b>Hemşirelik Önerisi:</b><br>{alert_msg}</p>
            </div>
        """, unsafe_allow_status=True)

    # Sağ Paneli Güncelle (Grafik)
    new_data = pd.DataFrame({"timestamp": [data["timestamp"]], "heart_rate": [data["heart_rate"]]})
    st.session_state.history = pd.concat([st.session_state.history, new_data]).tail(10)
    chart_placeholder.line_chart(st.session_state.history.set_index("timestamp"))

    time.sleep(2) # 2 saniyede bir güncelle
