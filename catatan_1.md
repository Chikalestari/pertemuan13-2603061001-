# Catatan Langkah 1

Alat AI dan versinya:Gemini (via Chrome) 

Hitungan tangan
- Pendapatan K02:Rp.648.000
- Pendapatan K04:Rp.560.000
- Total kelima menu:Rp.3.830.000

Nama kolom yang dipakai AI, dan dari mana asalnya:
Pada contoh kode `csv.DictReader`, AI memakai kolom `nama` dan `umur`. Kolom tersebut hanya contoh asumsi dari AI karena pada prompt awal belum diberikan informasi mengenai struktur atau nama kolom asli di dalam file `kantin.csv`.

Yang terjadi saat kode AI dijalankan pada kantin.csv:
- Jika menggunakan `csv.reader` atau `pandas`: Kode berhasil membaca dan menampilkan isi file `kantin.csv` dengan benar (selama file berada di folder yang sama dan pemisahnya koma).
- Jika menggunakan `csv.DictReader`: Muncul error `KeyError: 'nama'` (atau `KeyError: 'umur'`) karena nama kolom tersebut tidak ada di dalam file `kantin.csv`.
