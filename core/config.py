# core/config.py
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_PATH = os.path.join(BASE_DIR, "data", "cleaned_mbg_data.csv")

TARGET_ROWS_AUGMENTATION = 2500  # Data lebih besar untuk cakupan nasional

# Daftar 38 Provinsi Resmi Indonesia untuk Pemetaan Spasial
PROVINSI_INDONESIA = [
    "Aceh", "Sumatera Utara", "Sumatera Barat", "Riau", "Kepulauan Riau", "Jambi", 
    "Sumatera Selatan", "Bangka Belitung", "Bengkulu", "Lampung", "DKI Jakarta", 
    "Jawa Barat", "Banten", "Jawa Tengah", "DI Yogyakarta", "Jawa Timur", "Bali", 
    "Nusa Tenggara Barat", "Nusa Tenggara Timur", "Kalimantan Barat", "Kalimantan Tengah", 
    "Kalimantan Selatan", "Kalimantan Timur", "Kalimantan Utara", "Sulawesi Utara", 
    "Gorontalo", "Sulawesi Tengah", "Sulawesi Barat", "Sulawesi Selatan", "Sulawesi Tenggara", 
    "Maluku", "Maluku Utara", "Papua Barat", "Papua", "Papua Tengah", "Papua Pegunungan", 
    "Papua Selatan", "Papua Barat Daya"
]

LEXICON_RULES = {
    "KRITIS_ANGGARAN": {
        "keywords": ["korupsi", "disunat", "potong", "anggaran", "pangkas", "markup", "penyelewengan", "dana"],
        "sentiment": "Negatif",
        "porsi_range": (140, 190), "mutu_range": (20, 45), "biaya_range": (15000, 17000), "waktu_range": (50, 100)
    },
    "KRITIS_LOGISTIK": {
        "keywords": ["keracunan", "basi", "mual", "muntah", "telat", "protes", "kecewa", "lalat", "rambut", "hambar"],
        "sentiment": "Negatif",
        "porsi_range": (200, 240), "mutu_range": (5, 30), "biaya_range": (9500, 11500), "waktu_range": (60, 120)
    },
    "APRESIASI_NASIONAL": {
        "keywords": ["lancar", "sukses", "puji", "apresiasi", "gizi", "sehat", "puas", "mantap", "berhasil", "premium"],
        "sentiment": "Sangat Positif",
        "porsi_range": (330, 410), "mutu_range": (85, 100), "biaya_range": (14500, 15000), "waktu_range": (0, 15)
    },
    "STANDAR_SOP": {
        "sentiment": "Positif",
        "porsi_range": (285, 320), "mutu_range": (70, 84), "biaya_range": (13500, 14400), "waktu_range": (5, 25)
    },
    "UMUM_NETRAL": {
        "sentiment": "Netral",
        "porsi_range": (250, 284), "mutu_range": (50, 69), "biaya_range": (12500, 13400), "waktu_range": (20, 45)
    }
}