import streamlit as st
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

st.set_page_config(page_title="Hotel Booking Demand Analytics", page_icon="🏨", layout="wide")

st.title("🏨 Hotel Booking Demand Analytics Dashboard")
st.markdown("Analisis pola pemesanan, tingkat pembatalan, dan dinamika tarif kamar pada **City Hotel** dan **Resort Hotel**.")

@st.cache_data
def load_data():
    return pd.read_csv("hotel_cleaned.csv")

df = load_data()

st.sidebar.header("Filter Data")
hotel_options = df['hotel'].unique().tolist()
selected_hotel = st.sidebar.multiselect("Pilih Tipe Hotel:", options=hotel_options, default=hotel_options)

segment_options = df['market_segment'].unique().tolist()
selected_segment = st.sidebar.multiselect("Pilih Segmen Pasar:", options=segment_options, default=segment_options)

filtered_df = df[(df['hotel'].isin(selected_hotel)) & (df['market_segment'].isin(selected_segment))]

col1, col2, col3, col4 = st.columns(4)
cancel_rate = (filtered_df['is_canceled'].mean()) * 100
col1.metric("Total Pemesanan", f"{len(filtered_df):,}")
col2.metric("Tingkat Pembatalan", f"{cancel_rate:.1f}%")
col3.metric("Rata-rata Tarif (ADR)", f"€{filtered_df['adr'].mean():.2f}")
col4.metric("Rata-rata Lead Time", f"{filtered_df['lead_time'].mean():.0f} Hari")

st.divider()

left_col, right_col = st.columns(2)

with left_col:
    st.subheader("Status Pemesanan Berdasarkan Tipe Hotel")
    fig1, ax1 = plt.subplots(figsize=(7, 4))
    sns.countplot(data=filtered_df, x='hotel', hue='status_batal', palette='Set2', ax=ax1)
    ax1.set_xlabel("Tipe Hotel")
    ax1.set_ylabel("Jumlah Pemesanan")
    st.pyplot(fig1)

with right_col:
    st.subheader("Distribusi Lead Time vs Status Pembatalan")
    fig2, ax2 = plt.subplots(figsize=(7, 4))
    sns.boxplot(data=filtered_df, x='status_batal', y='lead_time', palette='coolwarm', ax=ax2)
    ax2.set_xlabel("Status Pemesanan")
    ax2.set_ylabel("Lead Time (Hari)")
    st.pyplot(fig2)

st.subheader("💡 Ringkasan Insight & Rekomendasi Strategis")
st.info("""
1. **Tingkat Pembatalan:** *City Hotel* memiliki rasio pembatalan lebih tinggi dibandingkan *Resort Hotel*.
2. **Pengaruh Lead Time:** Tamu yang memesan jauh-jauh hari (*lead time* panjang) memiliki kecenderungan jauh lebih besar untuk membatalkan pesanan.
3. **Musim Puncak (Peak Season):** Tarif harian rata-rata (ADR) melonjak tajam pada bulan Juli–Agustus.
4. **Rekomendasi Bisnis:** Terapkan kebijakan deposit (*Non-Refund*) pada pemesanan dengan *lead time* di atas 90 hari untuk menekan angka pembatalan.
""")
