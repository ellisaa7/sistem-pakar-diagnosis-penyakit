
from diagnosis import proses_diagnosis
from fuzzy_logic import hitung_tingkat_keparahan

# =====================================
# EVALUASI RULE-BASED
# =====================================

kasus_uji = [
    {
        "nama": "Common Cold",
        "gejala": ["Demam", "Batuk", "Sakit tenggorokan"],
        "target": ["Pola gejala mirip common cold"]
    },
    {
        "nama": "Rinitis Alergi",
        "gejala": [
            "Bersin",
            "Hidung gatal",
            "Mata gatal atau berair"
        ],
        "target": ["Pola gejala mirip rinitis alergi"]
    },
    {
        "nama": "Dispepsia",
        "gejala": [
            "Mual",
            "Perut terasa penuh atau kembung",
            "Sering sendawa"
        ],
        "target": ["Pola keluhan mirip dispepsia"]
    },
    {
        "nama": "Tidak Ada Kecocokan",
        "gejala": ["Sakit kepala"],
        "target": []
    },
    {
        "nama": "Gejala Tumpang Tindih",
        "gejala": [
            "Bersin",
            "Pilek",
            "Hidung tersumbat"
        ],
        "target": [
            "Pola gejala mirip common cold",
            "Pola gejala mirip rinitis alergi"
        ]
    }
]

print("=== EVALUASI RULE-BASED ===")

berhasil = 0

for kasus in kasus_uji:

    hasil = proses_diagnosis(kasus["gejala"])

    prediksi = {
        item["nama_pola"] for item in hasil
    }

    target = set(kasus["target"])

    if prediksi == target:
        status = "BERHASIL"
        berhasil += 1
    else:
        status = "GAGAL"

    print(f"{kasus['nama']}: {status}")

    if prediksi != target:
        print("Prediksi:", prediksi)
        print("Target:", target)


akurasi = berhasil / len(kasus_uji) * 100

print("\nJumlah pengujian:", len(kasus_uji))
print("Pengujian berhasil:", berhasil)
print(f"Akurasi pengujian fungsional: {akurasi:.2f}%")


# =====================================
# EVALUASI FUZZY LOGIC
# =====================================

print("\n=== EVALUASI FUZZY LOGIC ===")

kasus_fuzzy = [
    ("Ringan", {"Demam": "Ringan"}, "Ringan"),
    ("Sedang", {"Demam": "Sedang"}, "Sedang"),
    ("Berat", {"Demam": "Berat"}, "Berat")
]

daftar_skor = []
fuzzy_berhasil = 0

for nama, data, target in kasus_fuzzy:

    hasil = hitung_tingkat_keparahan(data)

    status = (
        hasil is not None
        and hasil["kategori"] == target
    )

    if status:
        fuzzy_berhasil += 1

    print(f"{nama}: {'BERHASIL' if status else 'GAGAL'}")

    if hasil:
        daftar_skor.append(hasil["skor"])
        print("Skor:", hasil["skor"])


# Memeriksa kenaikan skor
monoton = all(
    daftar_skor[i] < daftar_skor[i + 1]
    for i in range(len(daftar_skor) - 1)
)

print(
    "Konsistensi kenaikan skor:",
    "BERHASIL" if monoton else "GAGAL"
)

print(
    "Total pengujian Fuzzy:",
    fuzzy_berhasil,
    "dari",
    len(kasus_fuzzy)
)

# Menguji input kosong
hasil_kosong = hitung_tingkat_keparahan({})

print(
    "Pengujian input kosong:",
    "BERHASIL" if hasil_kosong is None else "GAGAL"
)
