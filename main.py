import pandas as pd

# 1. Tentukan lokasi file .csv Anda
# Ganti 'path/ke/file_eeg_anda.csv' dengan lokasi file Anda
file_path = 's00.csv/s00.csv'

try:
    # 2. Baca file .csv ke dalam sebuah DataFrame (tabel)
    df = pd.read_csv(file_path)

    # 3. Tampilkan 5 baris pertama untuk memastikan data terbaca
    print("--- 5 Baris Pertama Data ---")
    print(df.head())

    # 4. Tampilkan info (nama kolom, jumlah data, tipe data)
    print("\n--- Info Kolom (Channels) ---")
    print(df.info())

except FileNotFoundError:
    print(f"Error: File tidak ditemukan di '{file_path}'")
except Exception as e:
    print(f"Error saat membaca file: {e}")