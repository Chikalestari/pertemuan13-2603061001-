# Catatan Langkah 3

Angka K02, K04, dan total cocok dengan hitungan tangan? 
• Total keseluruhan sudah tepat: Penjumlahan seluruh total_pendapatan tiap menu (630.000 + 648.000 + 600.000 + 560.000 + 192.000) menghasilkan 2.630.000, yang sama persis dengan nilai "total_pendapatan_keseluruhan": 2630000.
• Rincian K02 & K04: Jika urutan menu pada file sesuai dengan urutan kode K01–K05, maka:
	• K02 (Mi Ayam, Bakso): jumlah_terjual = 36, total_pendapatan = 648.000 (harga satuan Rp18.000).
	• K04 (Bubur Pedas, Telur Asin): jumlah_terjual = 28, total_pendapatan = 560.000 (harga satuan Rp20.000).
Nama menu K03 di ringkasan.json utuh? YA

Daftar periksa (ada atau tidak ada, baris berapa)
- Berkas dibuka dengan with: ADA 
- encoding="utf-8" saat membaca dan menulis: ADA
- Modul csv, bukan split(","): ADA
- Porsi dan harga diubah dengan int(): ADA
- ensure_ascii=False pada json.dump: ADA
