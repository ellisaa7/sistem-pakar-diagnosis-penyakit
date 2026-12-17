
# ==========================================
# KNOWLEDGE BASE
# SISTEM PAKAR DIAGNOSIS PENYAKIT SEDERHANA
# ==========================================

DAFTAR_GEJALA = [
    "Demam",
    "Batuk",
    "Pilek",
    "Hidung tersumbat",
    "Bersin",
    "Sakit kepala",
    "Sakit tenggorokan",
    "Hidung gatal",
    "Mata gatal atau berair",
    "Rasa panas di dada atau ulu hati",
    "Perut terasa penuh atau kembung",
    "Mual",
    "Sering sendawa",
    "Asam atau cairan naik ke mulut"
]


ATURAN = {

    # RULE 1
    "Pola gejala mirip selesma (common cold)": {

        "gejala": [
            "Demam",
            "Batuk",
            "Pilek",
            "Hidung tersumbat",
            "Bersin",
            "Sakit kepala",
            "Sakit tenggorokan"
        ],

        "minimal_cocok": 2,

        "keterangan": (
            "Gejala yang dimasukkan memiliki "
            "kemiripan dengan pola gejala selesma."
        ),

        "referensi": {
            "nama": "CDC - About Common Cold",
            "url": "https://www.cdc.gov/common-cold/about/"
        }
    },


    # RULE 2
    "Pola gejala mirip rinitis alergi": {

        "gejala": [
            "Bersin",
            "Hidung gatal",
            "Pilek",
            "Hidung tersumbat",
            "Mata gatal atau berair",
            "Batuk"
        ],

        "minimal_cocok": 2,

        "keterangan": (
            "Gejala yang dimasukkan memiliki "
            "kemiripan dengan pola gejala rinitis alergi."
        ),

        "referensi": {
            "nama": "NHS - Allergic Rhinitis",
            "url": "https://www.nhs.uk/conditions/allergic-rhinitis/"
        }
    },


    # RULE 3
    "Pola keluhan mirip dispepsia": {

        "gejala": [
            "Rasa panas di dada atau ulu hati",
            "Perut terasa penuh atau kembung",
            "Mual",
            "Sering sendawa",
            "Asam atau cairan naik ke mulut"
        ],

        "minimal_cocok": 2,

        "keterangan": (
            "Gejala yang dimasukkan memiliki "
            "kemiripan dengan pola keluhan dispepsia."
        ),

        "referensi": {
            "nama": "NHS - Indigestion",
            "url": "https://www.nhs.uk/conditions/indigestion/"
        }
    }

}
