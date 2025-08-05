import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# ===== Data Kadar BK =====
data = {
    "Jenis Bahan Pakan": [
        "Rumput Gajah", "Rumput Raja", "Rumput Lapang", "Daun Jagung", "Daun Kacang Tanah",
        "Jerami Padi", "Jerami Jagung", "Jagung Pipilan Kering", "Dedak Padi (Bekatul)",
        "Bungkil Kedelai", "Bungkil Kelapa", "Ampas Tahu", "Ampas Bir", "Molases (Tetes Tebu)", "Kulit Kacang"
    ],
    "Kadar Air (%)": [
        "75–80", "75–80", "70–80", "70–75", "65–75",
        "10–15", "15–20", "12–15", "10–13",
        "10–12", "8–12", "80–90", "70–80", "±20", "8–12"
    ],
    "Kadar BK (%)": [
        "20–25", "20–25", "20–30", "25–30", "25–35",
        "85–90", "80–85", "85–88", "87–90",
        "88–90", "88–92", "10–20", "20–30", "±80", "88–92"
    ]
}
df = pd.DataFrame(data)

# ===== Header =====
st.title("🌾 Silase Estimator")
st.write("""
Aplikasi ini membantu peternak atau penyuluh pertanian memperkirakan hasil silase yang dapat diperoleh 
dari berbagai jenis bahan pakan.  
Menggunakan data **Kadar Bahan Kering (BK)** yang telah teruji serta mempertimbangkan **efisiensi proses silase** berdasarkan literatur.
""")

# ===== Tabel Data BK =====
st.subheader("📊 Data Kadar Bahan Kering (BK)")
st.dataframe(df, use_container_width=True)

# ===== Form Input & Hasil =====
st.subheader("🧮 Estimasi Hasil Silase")

col1, col2 = st.columns(2)

with col1:
    # Pilihan bahan
    bahan = st.selectbox("Pilih jenis bahan pakan:", df["Jenis Bahan Pakan"])
    
    # Input berat segar
    berat_segar = st.number_input("Masukkan berat bahan segar (kg):", min_value=0.0, step=1.0)
    
    # Efisiensi silase
    efisiensi_silase = st.number_input("Efisiensi proses silase (%):", min_value=50.0, max_value=100.0, value=90.0, step=1.0)
    
    # Opsi input BK manual
    bk_manual = st.checkbox("Masukkan BK manual (%)")
    if bk_manual:
        bk_avg = st.number_input("Kadar BK (%)", min_value=1.0, max_value=100.0, value=25.0)
    else:
        bk_str = df[df["Jenis Bahan Pakan"] == bahan]["Kadar BK (%)"].values[0]
        try:
            if "–" in bk_str:
                bk_min, bk_max = map(float, bk_str.replace("±", "").split("–"))
                bk_avg = (bk_min + bk_max) / 2
            elif "±" in bk_str:
                bk_avg = float(bk_str.replace("±", ""))
            else:
                bk_avg = float(bk_str)
        except:
            bk_avg = 25  # default jika parsing gagal

with col2:
    if st.button("Hitung Estimasi"):
        # Perhitungan BK & hasil silase
        bk_kg = berat_segar * (bk_avg / 100)
        hasil_silase = bk_kg * (efisiensi_silase / 100)

        st.success(f"**Kadar BK:** {bk_kg:.2f} kg")
        st.success(f"**Estimasi hasil silase:** {hasil_silase:.2f} kg")

        # Perhitungan tambahan bahan aditif (skala proporsional dari 100 kg hijauan)
        dedak_kg = (berat_segar / 100) * 5      # 5 kg per 100 kg hijauan
        molases_liter = (berat_segar / 100) * 2 # 2 liter per 100 kg hijauan
        em4_ml = (berat_segar / 100) * 100      # 100 ml per 100 kg hijauan
        air_liter = (berat_segar / 100) * 10    # 10 liter per 100 kg hijauan

        st.info(f"**Tambahan bahan aditif yang dibutuhkan:**\n"
                f"- Dedak halus: {dedak_kg:.2f} kg\n"
                f"- Molases: {molases_liter:.2f} liter\n"
                f"- EM4: {em4_ml:.2f} ml\n"
                f"- Air: {air_liter:.2f} liter")

        # Pie Chart
        fig, ax = plt.subplots()
        labels = ["Air & Kehilangan", "Bahan Kering Siap Pakai"]
        values = [berat_segar - hasil_silase, hasil_silase]
        colors = ["#a3c9a8", "#ffcc00"]
        ax.pie(values, labels=labels, autopct='%1.1f%%', colors=colors)
        ax.set_title("Komposisi Hasil Silase")
        st.pyplot(fig)

# ===== Panduan Pembuatan =====
st.subheader("📜 Panduan Pembuatan Silase (untuk 100 kg hijauan)")

with st.expander("Lihat langkah-langkah"):
    st.markdown("""
**Alat & Bahan:**
- Drum plastik / kantong plastik silase
- Parang atau chopper (pemotong hijauan)
- Timbangan, Ember, Terpal
- Hijauan segar (contoh: rumput gajah, daun jagung)
- Dedak halus, Molases / air gula
- EM4 Peternakan

**Cara Membuat:**
1. Potong hijauan ±3–5 cm.
2. Campurkan:
   - Dedak halus: 5 kg  
   - Molases: 2 liter dicampur dalam 10 liter air  
   - EM4: 100 ml dicampur larutan molases  
3. Aduk hingga merata.
4. Masukkan ke drum/kantong plastik sedikit demi sedikit sambil dipadatkan.
5. Tutup rapat dan simpan di tempat teduh selama 21 hari.
""")

# ===== Footer =====
st.markdown("---")
st.caption("by IDBU 9 Universitas Diponegoro")
st.caption("📌 Data diambil dari literatur peternakan | Dibuat dengan ❤️ menggunakan Streamlit")
