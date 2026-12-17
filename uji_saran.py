
from diagnosis import proses_diagnosis
from saran_kesehatan import ambil_saran_kesehatan

# =====================================
# PENGUJIAN SARAN KESEHATAN
# =====================================

kasus_uji = [
    {
        "nama": "Selesma",
        "gejala": [
            "Demam",
            "Batuk",
            "Sakit tenggorokan"
        ],
        "target": "Informasi Selesma"
    },
    {
        "nama": "Rinitis Alergi",
        "gejala": [
            "Bersin",
            "Hidung gatal",
            "Mata gatal atau berair"
        ],
        "target": "Informasi Rinitis Alergi"
    },
    {
        "nama": "Dispepsia",
        "gejala": [
            "Mual",
            "Perut terasa penuh atau kembung",
            "Sering sendawa"
        ],
        "target": "Informasi Dispepsia"
    },
    {
        "nama": "Tidak Ada Pola Cocok",
        "gejala": ["Sakit kepala"],
        "target": "Informasi Umum"
    }
]

print("=== PENGUJIAN SARAN KESEHATAN ===")

berhasil = 0

for kasus in kasus_uji:

    hasil_rule = proses_diagnosis(
        kasus["gejala"]
    )

    hasil_saran = ambil_saran_kesehatan(
        hasil_rule
    )

    ditemukan = any(
        item["judul"] == kasus["target"]
        for item in hasil_saran
    )

    if ditemukan:
        print(f"{kasus['nama']}: BERHASIL")
        berhasil += 1
    else:
        print(f"{kasus['nama']}: GAGAL")

print("\nTotal pengujian:", len(kasus_uji))
print("Berhasil:", berhasil)
print("Gagal:", len(kasus_uji) - berhasil)

persentase = berhasil / len(kasus_uji) * 100

print(f"Hasil pengujian: {persentase:.2f}%")
