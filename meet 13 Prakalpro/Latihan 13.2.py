informasi_pribadi = ('Revandra Levito Dandi','71251216', 'Klitren, DI YOGYAKARTA')  
identitas_nama, nomor_induk, lokasi_tinggal = informasi_pribadi 
print("NIM :", nomor_induk) 
print("NAMA :", identitas_nama) 
print("ALAMAT :", lokasi_tinggal) 
print() 
kode_mahasiswa = tuple(nomor_induk) 
print("NIM: \\", kode_mahasiswa) 
print() 
bagian_awal_nama = identitas_nama.split()[0].lower() 
karakter_nama_awal = tuple(bagian_awal_nama) 
print("NAMA DEPAN: \\", karakter_nama_awal) 
print() 
pisah_nama = identitas_nama.split() 
nama_terurut_terbalik = tuple(reversed(pisah_nama)) 
print("NAMA TERBALIK:", nama_terurut_terbalik)


