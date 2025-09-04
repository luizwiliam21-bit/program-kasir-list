menu = [
    {"nama": "Nasi Goreng","harga": 15000},
    {"nama": "Mie Goreng","harga": 20000},
    {"nama": "Bihun Goreng","harga": 25000}
]

def tampil_menu():
    print("\nMenu Makanan")
    for index, item in enumerate(menu, 1):
        print(f"{index}. {item['nama']} - Rp{item['harga']}")

def pesan():
    keranjang = []
    total_harga = 0
    while True:
        tampil_menu()
        try:
            pilihan = int(input("\nPilih nomor menu (atau ketik 0 untuk selesai) : "))
            if pilihan == 0:
                break
            if 1 <= pilihan <= len(menu):
                jumlah = int(input(f"Berapa banyak {menu[pilihan - 1]['nama']} yang ingin dipesan? "))
                keranjang.append({
                    "nama": menu[pilihan - 1]['nama'],
                    "harga": menu[pilihan - 1]['harga'],
                    "jumlah": jumlah
                })
                total_harga += menu[pilihan - 1]['harga']*jumlah
                
            else:
                print("Pilihan tidak valid")
        except ValueError:
                print("Masukkan angka yg valid")
    return keranjang, total_harga

pesanan, total = pesan()
print("\nStruk Pesanan:")
for item in pesanan:
    print(f"{item['jumlah']} x {item['nama']} - Rp{item['harga']*item['jumlah']}")
print(f"Total Harga: Rp{total}")