# Fungsi ekstraksi CSV, pembersihan data, & load ke DB
import pandas as pd
from core.database import get_engine

def extract_data(file_path):
    """
    EXTRACT: Membaca file CSV ke dalam memori sebagai DataFrame Pandas.
    """
    print(f"-> Memulai proses Extract dari: {file_path}")
    try:
        df = pd.read_csv(file_path)
        return df
    except FileNotFoundError:
        print("Error: File CSV tidak ditemukan. Pastikan path-nya benar.")
        return None

def transform_data(df):
    """
    TRANSFORM: Membersihkan dan memformat data agar siap masuk ke database.
    """
    print("-> Memulai proses Transform...")

    # 1. Hapus duplikat
    df = df.drop_duplicates()

    # 2. Standardisasi nama kolom
    df.columns = (
        df.columns
        .str.strip()
        .str.lower()
        .str.replace('-', '_')
        .str.replace(' ', '_')
    )

    # 🔍 DEBUG (optional, bisa kamu hapus nanti)
    print("Kolom setelah cleaning:", df.columns.tolist())

    # 3. Handling missing values (AMAN)
    if 'postal_code' not in df.columns:
        df['postal_code'] = '05702'
    else:
        df['postal_code'] = df['postal_code'].fillna('05702')

    # 4. Convert tanggal (aman)
    kolom_tanggal = ['order_date', 'ship_date']

    for col in kolom_tanggal:
        if col in df.columns:
            df[col] = pd.to_datetime(df[col], format='%d/%m/%Y', errors='coerce')

    # 5. Drop data invalid berdasarkan order_date
    if 'order_date' in df.columns:
        df = df.dropna(subset=['order_date'])

        # Buat kolom bulan (AMAN)
        df['order_month'] = df['order_date'].dt.to_period('M').astype(str)

    # 6. Drop sisa null (optional, hati-hati kalau data penting)
    print("Jumlah null sebelum drop:\n", df.isnull().sum())
    df = df.dropna()

    return df

def load_data(df, table_name):
    """
    LOAD: Menyimpan DataFrame yang sudah bersih ke dalam MySQL.
    """
    print(f"-> Memulai proses Load ke tabel '{table_name}' di database 'kba'...")
    engine = get_engine()

    try:
        df.to_sql(name=table_name, con=engine, if_exists='replace', index=False)
        print("SUKSES: Data berhasil dimuat ke database MySQL!")
    except Exception as e:
        print(f"Error saat Load data: {e}")