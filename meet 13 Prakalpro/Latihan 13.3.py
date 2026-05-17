nama_file = input("Masukkan nama file: ") 
try: 
    with open(nama_file, 'r') as berkas: 
        frekuensi_jam = {} 
         
        for baris in berkas: 
            if baris.startswith('From '): 
                bagian = baris.split() 
                if len(bagian) >= 6:  # Memastikan baris memiliki cukup bagian 
                    waktu = bagian[5] 
                    jam = waktu.split(':')[0] 
                    frekuensi_jam[jam] = frekuensi_jam.get(jam, 0) + 1 
         
        jam_terurut = sorted(frekuensi_jam.items()) 
         
        for jam, jumlah in jam_terurut: 
            print(f"{jam} {jumlah}") 
             
except FileNotFoundError: 
    print(f"File {nama_file} tidak dapat ditemukan") 
except Exception as error: 
    print(f"Terjadi masalah: {str(error)}")

    