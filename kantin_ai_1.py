# Sumber: jawaban AI untuk prompt Langkah 1
import csv

nama_file = 'kantin.csv'

# Membaca sebagai list
with open(nama_file, mode='r', encoding='utf-8') as file:
  reader = csv.reader(file)

  # Ambil baris header (judul kolom)
  header = next(reader)
  print('Header:', header)

  # Baca isi data
  for baris in reader:
    print(baris)

 
