
import sqlite3
import json
from datetime import datetime

# Nama database
DB_NAME = "riwayat.db"


# Membuat tabel database
def buat_tabel():

    with sqlite3.connect(DB_NAME) as conn:

        conn.execute("""
            CREATE TABLE IF NOT EXISTS riwayat (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                waktu TEXT NOT NULL,
                gejala TEXT NOT NULL,
                pola TEXT NOT NULL,
                skor REAL,
                kategori TEXT
            )
        """)


# Menyimpan hasil analisis
def simpan_riwayat(gejala, pola, skor, kategori):

    with sqlite3.connect(DB_NAME) as conn:

        conn.execute("""
            INSERT INTO riwayat
            (waktu, gejala, pola, skor, kategori)
            VALUES (?, ?, ?, ?, ?)
        """, (
            datetime.now().strftime("%d-%m-%Y %H:%M"),
            json.dumps(gejala, ensure_ascii=False),
            json.dumps(pola, ensure_ascii=False),
            skor,
            kategori
        ))


# Mengambil seluruh riwayat
def ambil_riwayat():

    with sqlite3.connect(DB_NAME) as conn:

        conn.row_factory = sqlite3.Row

        data = conn.execute("""
            SELECT * FROM riwayat
            ORDER BY id DESC
        """).fetchall()

    hasil = []

    for item in data:

        hasil.append({
            "id": item["id"],
            "waktu": item["waktu"],
            "gejala": json.loads(item["gejala"]),
            "pola": json.loads(item["pola"]),
            "skor": item["skor"],
            "kategori": item["kategori"]
        })

    return hasil


# Menghapus seluruh riwayat
def hapus_riwayat():

    with sqlite3.connect(DB_NAME) as conn:

        conn.execute("DELETE FROM riwayat")
