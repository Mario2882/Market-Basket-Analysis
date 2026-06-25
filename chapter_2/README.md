# 🛒 Market Basket Analysis (MBA) using Apriori Algorithm

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![Pandas](https://img.shields.io/badge/Pandas-v1.0+-orange.svg)
![Mlxtend](https://img.shields.io/badge/Mlxtend-v0.18+-green.svg)

Proyek ini bertujuan untuk membongkar pola tersembunyi dari perilaku belanja konsumen menggunakan teknik data mining **Market Basket Analysis (MBA)**. Dengan memanfaatkan **Algoritma Apriori**, sistem dapat mendeteksi produk-produk yang memiliki kecenderungan kuat untuk dibeli secara bersamaan (*cross-selling*).
Hasil dari analisis ini memberikan **Actionable Insights** yang sangat berharga bagi tim bisnis untuk mengoptimalkan tata letak barang (*product placement*), pembuatan paket promosi (*bundling*), dan rekomendasi produk otomatis.

---

## 🧠 Konsep Utama & Metrik Penilaian

Analisis ini didasarkan pada 3 pilar metrik asosiasi utama untuk mengukur kekuatan hubungan antar produk:

1. **Support**: Mengukur seberapa populer suatu kombinasi produk di dalam *seluruh* total transaksi.
2. **Confidence**: Tingkat kepastian atau akurasi aturan. Jika konsumen membeli Produk X, seberapa besar peluang (persentase) mereka juga akan membeli Produk Y.
3. **Lift (Hakim Garis)**: Metrik paling valid untuk membuktikan kekuatan hubungan asli. 
   - `Lift > 1`: Hubungan Positif (Saling tarik-menarik, sangat direkomendasikan untuk didekatkan/dibundel).
   - `Lift = 1`: Netral (Tidak ada pengaruh satu sama lain).
   - `Lift < 1`: Hubungan Negatif (Saling tolak-menolak).

---

## 🛠️ Alur Arsitektur Kode & Teknologi

Proyek ini dieksekusi menggunakan ekosistem interaktif Python Jupyter Notebook dengan pipeline data sebagai berikut:

1. **Data Cleaning & Preparation**: Proses berberes data mentah menggunakan modul kustom internal `babu.py` (fungsi `berberes`) untuk menghilangkan data bolong, merapikan struktur kolom, dan menyaring transaksi yang valid.
2. **One-Hot Encoding Matrix**: Mengubah transaksi retail menjadi matriks biner (`True`/`False` atau `1`/`0`) berbasis keranjang belanja sebagai syarat input algoritma.
3. **Frequent Itemsets Generation**: Menyaring kombinasi produk yang memenuhi ambang batas minimum popularitas menggunakan fungsi `apriori`.
4. **Rules Generation**: Menyusun aturan asosiasi final menggunakan fungsi `association_rules` dari pustaka `mlxtend`.

### Library yang Digunakan:
- `pandas` — Untuk manipulasi matriks dan struktur data tabel.
- `mlxtend.frequent_patterns` (`apriori`, `association_rules`) — Engine utama algoritma data mining.
- `importlib` — Untuk manajemen reload modul dinamis.

---

## 📈 Temuan Utama (Key Insights)
![Cohort Retention Heatmap](../images/market_basket_analysis.png)

Berdasarkan hasil eksekusi model pada dataset retail, ditemukan pola asosiasi yang sangat kuat pada kategori produk dekorasi lilin/penerangan:

```text
Aturan Asosiasi Terbaik:
{turquoise butterfly t-lights} -> {pink butterfly t-lights}
```
---
- `Confidence`: 74.2% Artinya, dari seluruh konsumen yang membeli lilin Turquoise Butterfly, 74.2% di antaranya terbukti pasti sekalian membeli lilin Pink Butterfly.
- `Lift Score`: 45.94 Angka Lift yang jauh melampaui angka 1 ini membuktikan bahwa hubungan kedua produk ini sangat valid, kuat, dan saling bergantung, bukan sekadar kebetulan konsumen sedang iseng belanja.
---
## 💡 Rekomendasi Strategi Bisnis (Actionable Actions)
Berdasarkan temuan data cadas di atas, berikut rekomendasi konkret untuk mendongkrak omzet penjualan:

1. **Product Bundling (Paket Promo)**:
Bikin paket produk gabungan bertema "Butterfly Candle Set" yang berisi varian warna Turquoise dan Pink dalam satu kemasan dengan potongan harga tipis. Strategi ini efektif untuk mempercepat perputaran stok di gudang.

2. **Smart Product Placement (Tata Letak Rak)**:
   Pada toko fisik, letakkan lilin varian Turquoise berdampingan langsung di sebelah varian Pink pada ketinggian mata (eye-level). Jangan memisahkan kedua barang ini di koridor rak yang berbeda agar konsumen tidak perlu berjalan jauh dan langsung terpicu untuk mengambil keduanya sekaligus.

## 🚀 Cara Menjalankan Proyek
1. Clone repositori ini ke komputer lokal Anda.
2. Pastikan library yang dibutuhkan sudah terinstal di environment Anda:
```text
Bash
pip install pandas mlxtend
```
3. Pastikan file modul pendukung babu.py berada dalam satu direktori yang sama dengan notebook.
4. Buka file data_mba_2.ipynb menggunakan PyCharm (Scientific Mode/Jupyter) atau Jupyter Lab, lalu jalankan sel secara berurutan dari atas ke bawah.

---

## 🤝 Let's Connect and Collaborate!
Proyek ini dikembangkan sebagai bagian dari portofolio implementasi *Data Science* pada sektor *Retail & E-commerce*. Seluruh metodologi dan aturan asosiasi yang dihasilkan dapat disesuaikan dengan skala dataset yang lebih besar.

Terima kasih banyak sudah mampir ke proyek Market Basket Analysis ini! Kalau Anda punya pertanyaan, ingin berdiskusi seputar data mining, atau tertarik untuk kolaborasi proyek cadas lainnya, jangan ragu buat colek saya di sini:

* **LinkedIn**: [Mario Baswara](https://www.linkedin.com/in/mario-baswara/)
* **Email**: [Mario](mailto:gombes.28@gmail.com)
* **GitHub**: [@Mario2882](https://github.com/Mario2882)

*Keep coding, keep analyzing, and let the data tell the story!* ☕🚀