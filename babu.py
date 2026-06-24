import pandas as pd
# Data Cleaning

def berberes(df):
    df_bersih = df.copy()

    # buat baris date
    df_bersih['date'] = pd.to_datetime(df_bersih['order_date']).dt.date.astype('datetime64[ns]')

    # Hapus semua baris tanpa customer_id
    df_bersih = df_bersih.dropna(subset=['customer_id'])

    # buat semua produk name jadi huruf kecil
    df_bersih['product_name'] = df_bersih['product_name'].str.lower()

    # hapus baris harga yang bernilai negatif
    df_bersih = df_bersih[df_bersih['price'] > 0]
    # Ubah nilai kuantiti negatif menjadi positif
    df_bersih['quantity'] = df_bersih['quantity'].abs()

    # Hapus baris status cancelled, yang berawalan hutuf 'C'
    df_bersih = df_bersih[~df_bersih['order_id'].str.startswith('C')]

    # buat nilai amount, perkalian kuantiti dan harga
    df_bersih['amount'] = df_bersih['quantity'] * df_bersih['price']

    # Hapus baris kalimat test pada product_code dan product_name
    df_bersih = df_bersih[(~df_bersih['product_code'].str.lower().str.contains('test')) |
                         (~df_bersih['product_name'].str.contains('test'))]

    return df_bersih