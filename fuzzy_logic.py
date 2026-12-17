
# ==========================================
# FUZZY LOGIC - METODE SUGENO
# ==========================================

# Fungsi keanggotaan
def fungsi_keanggotaan(x, a, b, c):

    if x <= a or x >= c:
        return 1.0 if x == b else 0.0

    elif a < x < b:
        return (x - a) / (b - a)

    elif b <= x < c:
        return (c - x) / (c - b)

    return 0.0


# Proses fuzzifikasi
def fuzzifikasi(nilai):

    return {
        "Ringan": fungsi_keanggotaan(nilai, 0, 0, 5),
        "Sedang": fungsi_keanggotaan(nilai, 2, 5, 8),
        "Berat": fungsi_keanggotaan(nilai, 5, 10, 10)
    }


# Proses perhitungan Fuzzy Sugeno
def hitung_tingkat_keparahan(tingkat):

    if not tingkat:
        return None

    nilai_input = {
        "Ringan": 3,
        "Sedang": 5,
        "Berat": 7
    }

    nilai_output = {
        "Ringan": 2,
        "Sedang": 5,
        "Berat": 8
    }

    total_skor = 0
    jumlah_gejala = 0

    for gejala, kategori in tingkat.items():

        nilai = nilai_input[kategori]

        derajat = fuzzifikasi(nilai)

        pembilang = sum(
            derajat[k] * nilai_output[k]
            for k in derajat
        )

        penyebut = sum(derajat.values())

        if penyebut > 0:

            skor = pembilang / penyebut

            total_skor += skor
            jumlah_gejala += 1

    if jumlah_gejala == 0:
        return None

    skor_akhir = total_skor / jumlah_gejala

    # Perbaikan klasifikasi keluaran
    if skor_akhir < 4:
        kategori_akhir = "Ringan"

    elif skor_akhir < 6.5:
        kategori_akhir = "Sedang"

    else:
        kategori_akhir = "Berat"

    keanggotaan_akhir = fuzzifikasi(skor_akhir)

    return {
        "skor": round(skor_akhir, 2),
        "kategori": kategori_akhir,
        "keanggotaan": {
            k: round(v, 3)
            for k, v in keanggotaan_akhir.items()
        }
    }
