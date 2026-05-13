import hashlib

penyimpanan_akun = {}

def sistem_keamanan():
    while True:
        print("\n" + "="*30)
        print("SISTEM AUTENTIKASI SHA-256")
        print("="*30)
        print("1. Registrasi Akun")
        print("2. Login Aplikasi")
        print("3. Keluar")
        
        opsi = input("Silakan pilih menu (1/2/3): ")
        
        if opsi == '1':
            print("\n--- FORM REGISTRASI ---")
            id_pengguna = input("Ketik Username: ")
            
            if id_pengguna in penyimpanan_akun:
                print("Peringatan: Username sudah terdaftar!")
                continue
                
            kata_sandi = input("Ketik Password: ")
            
            sandi_acak = hashlib.sha256(kata_sandi.encode()).hexdigest()
            
            penyimpanan_akun[id_pengguna] = sandi_acak
            
            print("\n[!] Registrasi sukses dilakukan.")
            print(f"[!] Hash Password Anda: {sandi_acak}")
            
        elif opsi == '2':
            print("\n--- FORM LOGIN ---")
            id_cek = input("Username: ")
            sandi_cek = input("Password: ")
            
            if id_cek in penyimpanan_akun:
                hash_input = hashlib.sha256(sandi_cek.encode()).hexdigest()
                
                if hash_input == penyimpanan_akun[id_cek]:
                    print("\n>> Status: LOGIN BERHASIL! Akses diterima. <<")
                else:
                    print("\n>> Status: LOGIN GAGAL! Password yang dimasukkan salah. <<")
            else:
                print("\n>> Status: LOGIN GAGAL! Username tidak ditemukan. <<")
                
        elif opsi == '3':
            print("\nTerima kasih telah menggunakan sistem ini. Program ditutup.")
            break
            
        else:
            print("\nInput tidak valid, silakan pilih angka 1, 2, atau 3.")

sistem_keamanan()