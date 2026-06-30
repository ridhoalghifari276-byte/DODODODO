nama = ["ayam", "sapi", "babi"]
harga = [15000, 12000, 10000]
syarat_min = [5, 2, 3]
persen_diskon = [0.10, 0.15, 0.12]

berat_beli = [0, 0, 0]  

while True:
    daging = input("Masukkan Jenis Daging (ayam/sapi/babi), atau ketik 'cukup' jika selesai: ").lower()
    if daging == "cukup":
        break
    if daging not in nama:
        print("Jenis daging tidak dikenali, coba lagi.")
        continue
    
    i = nama.index(daging)
    berat = float(input(f"Masukkan Berat {daging} (kg, boleh pakai koma): ").replace(",", "."))
    berat_beli[i] += berat

total_bayar = 0
print("\n--- Total Belanja ---")

for i in range(3):
    if berat_beli[i] == 0:
        continue
    subtotal = harga[i] * berat_beli[i]
    if berat_beli[i] >= syarat_min[i]:
        subtotal -= subtotal * persen_diskon[i]
        print(f"{nama[i].capitalize()}: {berat_beli[i]} kg -> diskon {int(persen_diskon[i]*100)}% -> Rp{subtotal}")
    else:
        print(f"{nama[i].capitalize()}: {berat_beli[i]} kg -> Rp{subtotal}")
    total_bayar += subtotal

print(f"\nTotal yang harus dibayar: Rp{total_bayar}")