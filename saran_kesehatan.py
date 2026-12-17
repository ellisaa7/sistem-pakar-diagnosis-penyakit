
# ==========================================
# INFORMASI DAN SARAN KESEHATAN
# ==========================================

SARAN_KESEHATAN = {

    "Pola gejala mirip selesma (common cold)": {

        "judul": "Informasi Selesma",

        "keterangan": (
            "Gejala yang dipilih memiliki kemiripan "
            "dengan pola gejala selesma."
        ),

        "saran": [
            "Istirahat yang cukup.",
            "Penuhi kebutuhan cairan tubuh.",
            "Jaga kebersihan tangan.",
            "Terapkan etika batuk dan bersin.",
            "Pantau perkembangan gejala."
        ],

        "referensi_nama": "CDC - Manage Common Cold",

        "referensi_url": "https://www.cdc.gov/common-cold/treatment/index.html"
    },


    "Pola gejala mirip rinitis alergi": {

        "judul": "Informasi Rinitis Alergi",

        "keterangan": (
            "Gejala yang dipilih memiliki kemiripan "
            "dengan pola gejala rinitis alergi."
        ),

        "saran": [
            "Perhatikan kemungkinan pemicu alergi.",
            "Usahakan menghindari pemicu alergi "
            "yang sudah diketahui.",
            "Jaga kebersihan lingkungan.",
            "Konsultasikan kepada tenaga kesehatan "
            "apabila keluhan mengganggu aktivitas."
        ],

        "referensi_nama": "NHS - Allergic Rhinitis",

        "referensi_url": "https://www.nhs.uk/conditions/allergic-rhinitis/"
    },


    "Pola keluhan mirip dispepsia": {

        "judul": "Informasi Dispepsia",

        "keterangan": (
            "Gejala yang dipilih memiliki kemiripan "
            "dengan pola keluhan dispepsia."
        ),

        "saran": [
            "Perhatikan makanan dan minuman "
            "yang memicu keluhan.",
            "Hindari makanan yang diketahui "
            "memperburuk keluhan.",
            "Hindari berbaring segera setelah makan.",
            "Konsultasikan kepada tenaga kesehatan "
            "apabila keluhan sering berulang."
        ],

        "referensi_nama": "NHS - Indigestion",

        "referensi_url": "https://www.nhs.uk/conditions/indigestion/"
    }

}


# ==========================================
# FUNGSI MENGAMBIL SARAN
# ==========================================

def ambil_saran_kesehatan(hasil_rule):

    daftar_saran = []

    for item in hasil_rule:

        nama_pola = item["nama_pola"]

        if nama_pola in SARAN_KESEHATAN:

            daftar_saran.append(
                SARAN_KESEHATAN[nama_pola]
            )

    # Jika tidak ada pola yang cocok
    if not daftar_saran:

        daftar_saran.append({

            "judul": "Informasi Umum",

            "keterangan": (
                "Sistem tidak menemukan pola gejala "
                "yang memenuhi aturan dalam Knowledge Base."
            ),

            "saran": [
                "Jangan menyimpulkan kondisi kesehatan "
                "hanya berdasarkan hasil aplikasi.",
                "Pantau perkembangan gejala.",
                "Konsultasikan kepada tenaga kesehatan "
                "jika keluhan menetap atau mengganggu aktivitas."
            ],

            "referensi_nama": "Kementerian Kesehatan RI",

            "referensi_url": "https://www.kemkes.go.id/"
        })

    return daftar_saran
