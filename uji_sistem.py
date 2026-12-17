
from diagnosis import proses_diagnosis
from fuzzy_logic import hitung_tingkat_keparahan

# =====================================
# PENGUJIAN RULE-BASED
# =====================================

pengujian = [
    {
        "nama": "Pola gejala mirip flu",
        "gejala": [
            "Demam",
            "Batuk",
            "Sakit tenggorokan"
        ],
        "target": "Pola gejala mirip selesma (common cold)"
    },
    {
        "nama": "Pola gejala alergi",
        "gejala": [
            "Bersin",
            "Hidung gatal",
            "Mata gatal atau berair"
        ],
        "target": "Pola gejala mirip rinitis alergi"
    },
    {
        "nama": "Pola keluhan pencernaan",
        "gejala": [
            "Mual",
            "Perut terasa penuh atau kembung",
            "Sering sendawa"
        ],
        "target": "Pola keluhan mirip dispepsia"
    }
]

print("=== PENGUJIAN RULE-BASED ===")

for kasus in pengujian:

    hasil = proses_diagnosis(kasus["gejala"])

    ditemukan = any(
        item["nama_pola"] == kasus["target"]
        for item in hasil
    )

    status = "BERHASIL" if ditemukan else "GAGAL"

    print(f"{kasus['nama']}: {status}")


# Menguji gejala yang tidak memenuhi aturan
hasil_kosong = proses_diagnosis(["Sakit kepala"])

print(
    "Pengujian tanpa pola cocok:",
    "BERHASIL" if not hasil_kosong else "GAGAL"
)



# =====================================
# PENGUJIAN FUZZY LOGIC
# =====================================

print("\n=== PENGUJIAN FUZZY LOGIC ===")

kasus_fuzzy = [
    {
        "nama": "Tingkat Ringan",
        "data": {"Demam": "Ringan"},
        "target": "Ringan"
    },
    {
        "nama": "Tingkat Sedang",
        "data": {"Demam": "Sedang"},
        "target": "Sedang"
    },
    {
        "nama": "Tingkat Berat",
        "data": {"Demam": "Berat"},
        "target": "Berat"
    }
]

for kasus in kasus_fuzzy:

    hasil = hitung_tingkat_keparahan(
        kasus["data"]
    )

    status = (
        "BERHASIL"
        if hasil and hasil["kategori"] == kasus["target"]
        else "GAGAL"
    )

    print(
        f"{kasus['nama']}: {status}"
    )

    if hasil:
        print("Skor:", hasil["skor"])
        print("Kategori:", hasil["kategori"])


# Menguji input campuran
data_campuran = {
    "Demam": "Ringan",
    "Batuk": "Sedang",
    "Pilek": "Berat"
}

hasil_campuran = hitung_tingkat_keparahan(
    data_campuran
)

print(
    "Pengujian input campuran:",
    "BERHASIL" if hasil_campuran else "GAGAL"
)


# Menguji input kosong
hasil_kosong_fuzzy = hitung_tingkat_keparahan({})

print(
    "Pengujian input kosong:",
    "BERHASIL"
    if hasil_kosong_fuzzy is None
    else "GAGAL"
)
