import streamlit as st

# Konfigurasi Halaman & Branding
st.set_page_config(
    page_title="Kawan Tumbuh - Edukasi & Pelatihan Manufaktur",
    page_icon="🌱",
    layout="wide"
)

# === TAUTAN RESMI GOOGLE FORM KAWAN TUMBUH ===
LINK_GOOGLE_FORM = "https://docs.google.com/forms/d/e/1FAIpQLSeyj_rlokUrhp0tRAJOwEhoXURh01cf4pc_DwU3cjeIoTOUrQ/viewform?usp=publish-editor"

# --- HEADER / HERO SECTION ---
st.title("🌱 Kawan Tumbuh")
st.subheader("Mitra Tumbuh Bertransformasi untuk SDM & Industri Manufaktur")

# Highlight Banner Webinar Gratis
st.success("🎉 **EVENT PERDANA KAWAN TUMBUH (FREE WEBINAR)**")
col_webinar1, col_webinar2 = st.columns([2, 1])

with col_webinar1:
    st.markdown("## 🛡️ Free Webinar: Basic HSE in Manufacturing")
    st.write(
        "Pahami landasan dasar *Health, Safety, and Environment* (HSE) untuk menciptakan "
        "lingkungan kerja pabrik yang aman, patuh regulasi, dan produktif. Sangat cocok untuk "
        "fresh graduate, operator, maupun profesional manufaktur!"
    )
    st.markdown("""
    * 💸 **Biaya:** Gratis 100%
    * 📜 **Fasilitas:** E-Certificate & Relasi Industri
    * 🎁 **Bonus:** Akses Komunitas & Diskusi Teknis Kawan Tumbuh
    
    ---
    ### 📋 Syarat Pendaftaran Mudah:
    1. Follow Instagram **@kawanntumbuh**
    2. Share postingan webinar di Instagram Story pribadi
    3. Upload bukti screenshot pada form pendaftaran
    """)

with col_webinar2:
    st.info("📌 **Amankan Kursi Anda**")
    st.write("Klik tombol di bawah ini untuk mengisi formulir pendaftaran resmi:")
    st.link_button("👉 DAFTAR WEBINAR SEKARANG", LINK_GOOGLE_FORM, type="primary", use_container_width=True)

st.markdown("---")

# --- ROADMAP PROGRAM PERTUMBUHAN ---
st.header("🗺️ Roadmap Program Kawan Tumbuh")
st.write("Jadwal rangkaian kelas dan pelatihan edukasi manufaktur mendatang:")

col_r1, col_r2, col_r3 = st.columns(3)

with col_r1:
    st.markdown("### 1️⃣ Event Terdekat")
    st.markdown("**Free Webinar: Basic HSE**")
    st.caption("Fokus pada fondasi K3, identifikasi bahaya, & keselamatan kerja pabrik.")

with col_r2:
    st.markdown("### 2️⃣ Next Webinar / Class")
    st.markdown("**Basic Excel untuk Data Analysis**")
    st.caption("Menguasai olah data produksi, statistik dasar, & kalkulasi praktis manufaktur.")

with col_r3:
    st.markdown("### 3️⃣ Upcoming Class")
    st.markdown("**Basic Power BI**")
    st.caption("Visualisasi laporan operasional & pembuatan dashboard interaktif secara otomatis.")

st.markdown("---")

# --- BANNER AJAKAN PENDAFTARAN BAWAH ---
st.header("📝 Siap Belajar Bersama Kawan Tumbuh?")
st.write("Kuota peserta terbatas untuk menjaga kualitas ruang diskusi Zoom!")

col_b1, col_b2 = st.columns([3, 1])
with col_b1:
    st.write("Pastikan kamu sudah mem-follow Instagram **@kawanntumbuh** dan mengunggah bukti share story saat mengisi formulir.")
with col_b2:
    st.link_button("Isi Form Pendaftaran", LINK_GOOGLE_FORM, use_container_width=True)

# --- FOOTER ---
st.markdown("---")
st.caption("© 2026 Kawan Tumbuh. All rights reserved.")