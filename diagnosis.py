
from knowledge_base import ATURAN


def proses_diagnosis(gejala_dipilih):

    hasil = []

    for nama_pola, aturan in ATURAN.items():

        gejala_cocok = [
            gejala
            for gejala in aturan["gejala"]
            if gejala in gejala_dipilih
        ]

        jumlah_cocok = len(gejala_cocok)

        if jumlah_cocok >= aturan["minimal_cocok"]:

            hasil.append({

                "nama_pola": nama_pola,

                "gejala_cocok": gejala_cocok,

                "jumlah_cocok": jumlah_cocok,

                "minimal_cocok": aturan["minimal_cocok"],

                "keterangan": aturan["keterangan"],

                "referensi": aturan["referensi"]

            })

    hasil.sort(
        key=lambda item: item["jumlah_cocok"],
        reverse=True
    )

    return hasil
