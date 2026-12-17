
from database import (
    buat_tabel,
    simpan_riwayat,
    ambil_riwayat,
    hapus_riwayat
)
from saran_kesehatan import ambil_saran_kesehatan
from datetime import datetime
import streamlit as st

from knowledge_base import DAFTAR_GEJALA
from diagnosis import proses_diagnosis
from fuzzy_logic import hitung_tingkat_keparahan
buat_tabel()
# =====================================
# KONFIGURASI APLIKASI
# =====================================

st.set_page_config(
    page_title="Sistem Pakar Kesehatan",
    page_icon="🏥",
    layout="wide"
)

# =====================================
# DESAIN TAMPILAN
# =====================================

st.markdown("""
<style>
    .main {
        background-color: #f5f8fc;
    }

    .block-container {
        padding-top: 2rem;
        padding-bottom: 3rem;
    }

    .hero {
        background: linear-gradient(120deg, #164e83, #2878bd);
        padding: 30px;
        border-radius: 15px;
        color: white;
        margin-bottom: 25px;
    }

    .hero h1 {
        color: white;
    }

    .hero p {
        color: #e6f2ff;
        font-size: 16px;
    }
</style>
""", unsafe_allow_html=True)

# =====================================
# SIDEBAR
# =====================================

with st.sidebar:
    st.title("🏥 Sistem Pakar")

    st.write("Diagnosis Penyakit Sederhana")

    st.divider()

    st.write("**Metode AI:**")
    st.write("1. Rule-Based")
    st.write("2. Fuzzy Logic (Sugeno)")

    st.divider()

    st.caption(
        "Prototipe edukasi Artificial Intelligence"
    )

# =====================================
# HEADER
# =====================================

st.markdown("""
<div class="hero">
    <h1>🏥 Sistem Pakar Diagnosis Penyakit</h1>
    <p>
    Sistem informasi untuk membantu mengenali
    pola gejala berdasarkan data yang dimasukkan.
    </p>
</div>
""", unsafe_allow_html=True)

st.info(
    "Pilih gejala yang dirasakan dan masukkan "
    "tingkat keparahannya untuk memulai analisis."
)

# =====================================
# FORM PEMILIHAN GEJALA
# =====================================

st.subheader("1. Pilih Gejala")

gejala_dipilih = st.multiselect(
    "Pilih satu atau beberapa gejala:",
    options=DAFTAR_GEJALA,
    key="gejala_pilihan"
)

tingkat = {}

if gejala_dipilih:

    st.subheader("2. Tingkat Keparahan")

    st.caption(
        "Pilih tingkat keparahan berdasarkan pengalaman "
        "yang ingin digunakan dalam pengujian sistem."
    )

    for gejala in gejala_dipilih:

        tingkat[gejala] = st.selectbox(
            gejala,
            ["Ringan", "Sedang", "Berat"],
            key=f"tingkat_{gejala}"
        )

# =====================================
# PROSES ANALISIS
# =====================================

st.divider()

if st.button(
    "🔍 Proses Analisis",
    use_container_width=True
):

    if not gejala_dipilih:

        st.warning(
            "Silakan pilih minimal satu gejala."
        )

    else:

        hasil_rule = proses_diagnosis(
            gejala_dipilih
        )

        hasil_fuzzy = hitung_tingkat_keparahan(
            tingkat
        )

       
        # Menyimpan hasil analisis terbaru

        st.session_state["hasil_analisis"] = {
            "gejala": list(gejala_dipilih),
            "tingkat": dict(tingkat),
            "rule": hasil_rule,
            "fuzzy": hasil_fuzzy
        }

        # Menyimpan hasil ke database

        simpan_riwayat(
            gejala=dict(tingkat),

            pola=[
                item["nama_pola"]
                for item in hasil_rule
            ],

            skor=hasil_fuzzy["skor"]
                if hasil_fuzzy else None,

            kategori=hasil_fuzzy["kategori"]
                if hasil_fuzzy else "-"
        )



# =====================================
# HASIL ANALISIS
# =====================================

data = st.session_state.get("hasil_analisis")

if data:

    st.divider()

    st.header("3. Hasil Analisis Sistem")

    kolom1, kolom2 = st.columns(2)

    with kolom1:

        st.metric(
            "Jumlah Gejala",
            len(data["gejala"])
        )

    with kolom2:

        st.metric(
            "Pola Gejala yang Cocok",
            len(data["rule"])
        )

 
    # HASIL RULE-BASED

    st.subheader("A. Hasil Rule-Based")

    if data["rule"]:

        for item in data["rule"]:

            with st.expander(
                item["nama_pola"],
                expanded=True
            ):

                st.write(item["keterangan"])

                st.write("Gejala yang cocok:")

                for gejala in item["gejala_cocok"]:
                    st.write(f"- {gejala}")

                st.caption(
                    f"Jumlah gejala cocok: "
                    f"{len(item['gejala_cocok'])}"
                )

                referensi = item["referensi"]

                st.write("Sumber informasi:")

                st.markdown(
                    f"[{referensi['nama']}]({referensi['url']})"
                )

                st.caption(
                    "Ambang kecocokan merupakan parameter "
                    "prototipe, bukan standar diagnosis medis."
                )

    else:

        st.warning(
            "Tidak ditemukan pola yang memenuhi aturan "
            "dalam Knowledge Base."
        )

    # =====================================
    # INFORMASI DAN SARAN KESEHATAN
    # =====================================

    st.subheader("B. Informasi dan Saran Kesehatan")

    daftar_saran = ambil_saran_kesehatan(
        data["rule"]
    )

    for info in daftar_saran:

        with st.expander(
            info["judul"],
            expanded=True
        ):

            st.write(info["keterangan"])

            st.write("Saran umum:")

            for saran in info["saran"]:

                st.markdown(f"- {saran}")

            st.markdown(
                f"Sumber informasi: "
                f"[{info['referensi_nama']}]"
                f"({info['referensi_url']})"
            )

    st.warning(
        "Informasi ini hanya untuk edukasi dan "
        "tidak menggantikan diagnosis dokter. "
        "Jika mengalami kesulitan bernapas, nyeri dada, "
        "atau kondisi memburuk dengan cepat, segera "
        "beri tahu orang dewasa tepercaya dan cari "
        "bantuan medis."
    )

    # HASIL FUZZY LOGIC

    st.subheader("B. Hasil Fuzzy Logic")

    fuzzy = data["fuzzy"]

    if fuzzy:

        st.metric(
            "Skor Internal Fuzzy",
            f"{fuzzy['skor']} / 10"
        )

        st.write(
            f"Kategori keluaran model: "
            f"**{fuzzy['kategori']}**"
        )

        st.progress(
            min(max(fuzzy["skor"] / 10, 0.0), 1.0)
        )

        with st.expander("Detail Derajat Keanggotaan"):

            for kategori, nilai in fuzzy[
                "keanggotaan"
            ].items():

                st.write(
                    f"{kategori}: {nilai}"
                )

    # =====================================
    # RINGKASAN HASIL TERINTEGRASI
    # =====================================

    st.subheader("C. Ringkasan Hasil Terintegrasi")

    st.write("**Hasil Rule-Based:**")

    if data["rule"]:

        for item in data["rule"]:
            st.write(f"- {item['nama_pola']}")

    else:
        st.write("Tidak ditemukan pola yang memenuhi aturan.")

    st.write("**Hasil Fuzzy Logic:**")

    if fuzzy:
        st.write(
            f"- Skor: {fuzzy['skor']} / 10"
        )

        st.write(
            f"- Kategori model: {fuzzy['kategori']}"
        )

    st.info(
        "Kedua metode mengolah data dari pemeriksaan "
        "yang sama. Rule-Based mencocokkan pola gejala, "
        "sedangkan Fuzzy Logic mengolah tingkat keparahan "
        "yang dipilih pengguna."
    )

    # RINGKASAN INPUT

    st.subheader("D. Ringkasan Gejala")

    for gejala, kategori in data["tingkat"].items():

        st.write(
            f"- **{gejala}** — {kategori}"
        )

    # PERINGATAN

    st.warning(
        "Hasil ini merupakan keluaran prototipe edukasi, "
        "bukan diagnosis medis. Skor fuzzy bukan persentase "
        "risiko penyakit dan tidak dapat digunakan untuk "
        "menentukan penyakit atau pengobatan."
    )

    if st.button(
        "🔄 Mulai Ulang",
        use_container_width=True
    ):

        st.session_state.pop("hasil_analisis", None)
        st.rerun()

# =====================================
# RIWAYAT ANALISIS
# =====================================

riwayat = st.session_state.get(
    "riwayat_analisis", []
)

if riwayat:

    st.divider()

    st.header("4. Riwayat Analisis")

    st.caption(
        "Daftar analisis yang dilakukan dalam sesi aplikasi ini."
    )

    for i, item in enumerate(riwayat):

        with st.expander(
            f"Analisis {i + 1} - {item['waktu']}"
        ):

            st.write("Gejala yang dimasukkan:")

            for gejala, kategori in item["gejala"].items():

                st.write(
                    f"- {gejala}: {kategori}"
                )

            st.write("Pola gejala yang cocok:")

            if item["pola"]:

                for pola in item["pola"]:
                    st.write(f"- {pola}")

            else:

                st.write("Tidak ditemukan pola yang cocok.")

            st.write(
                f"Skor internal Fuzzy: {item['skor']}"
            )

            st.write(
                f"Kategori model: {item['kategori']}"
            )

    if st.button(
        "Hapus Semua Riwayat",
        use_container_width=True
    ):

        st.session_state["riwayat_analisis"] = []

        st.session_state.pop(
            "hasil_analisis", None
        )

        st.rerun()

# =====================================
# FOOTER
# =====================================

st.divider()

st.caption(
    "Sistem Pakar Diagnosis Penyakit Sederhana | "
    "Proyek Akhir Artificial Intelligence"
)

# =====================================
# RIWAYAT ANALISIS DATABASE
# =====================================

riwayat = ambil_riwayat()

st.divider()

st.header("F. Riwayat Analisis")

if riwayat:

    st.caption(
        "Riwayat pemeriksaan yang tersimpan dalam database."
    )

    for i, item in enumerate(riwayat):

        with st.expander(
            f"Analisis {i + 1} - {item['waktu']}"
        ):

            st.write("Gejala yang dimasukkan:")

            for gejala, kategori in item["gejala"].items():
                st.write(f"- {gejala}: {kategori}")

            st.write("Pola gejala yang cocok:")

            if item["pola"]:

                for pola in item["pola"]:
                    st.write(f"- {pola}")

            else:
                st.write("Tidak ditemukan pola yang cocok.")

            st.write(f"Skor Fuzzy: {item['skor']}")
            st.write(f"Kategori model: {item['kategori']}")

    if st.button("Hapus Semua Riwayat"):

        hapus_riwayat()
        st.rerun()

else:

    st.info("Belum ada riwayat analisis.")
