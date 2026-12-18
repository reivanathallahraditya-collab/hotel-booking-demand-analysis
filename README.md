# Hotel Booking Demand Analysis & Cancellation Prediction

## Deskripsi Proyek
Proyek ini merupakan analisis data *end-to-end* terhadap dataset **Hotel Booking Demand** untuk mengidentifikasi pola pemesanan, dinamika tarif kamar harian (*Average Daily Rate*), serta faktor-faktor utama yang memengaruhi pembatalan reservasi pada **City Hotel** dan **Resort Hotel**.

## Informasi Dataset
- **Dataset:** Hotel Booking Demand (`hotel_bookings.csv`)
- **Variabel Utama:** Tipe hotel, waktu tunggu pemesanan (*lead time*), bulan kedatangan, lama menginap, segmen pasar, tipe deposit, tarif kamar (*ADR*), dan status pembatalan (`is_canceled`).

## Cara Instalasi & Menjalankan Dashboard
1. Clone repository ini atau unduh seluruh file.
2. Instal seluruh *library* yang dibutuhkan:
   ```bash
   pip install -r requirements.txt
   ```
3. Jalankan dashboard Streamlit secara lokal:
   ```bash
   streamlit run dashboard.py
   ```

## Ringkasan Insight Utama
- **Tingkat Pembatalan:** *City Hotel* memiliki volume pemesanan dan tingkat pembatalan lebih tinggi dibandingkan *Resort Hotel*.
- **Pola Musiman:** Tarif kamar rata-rata (ADR) mencapai puncaknya pada bulan **Juli–Agustus** (*peak season*).
- **Pengaruh Lead Time & Deposit:** Pemesanan dengan *lead time* panjang dan tanpa deposit memiliki risiko pembatalan tertinggi.
-
