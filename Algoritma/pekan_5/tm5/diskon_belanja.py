total_belanja = float(input("Masukan total belanja: "))

if total_belanja >= 100000:
    diskon = 0.1
    potongan = total_belanja * diskon
    harga_akhir = total_belanja - potongan
else:
    diskon = 0
    potongan = 0
    harga_akhir = total_belanja

print(f"""
=== Hasil Perhitungan ===
Total Belanja: {total_belanja:,.2f}
Diskon: {diskon:,.2f}
Potongan: {potongan:,.2f}
Harga akhir: {harga_akhir:,.2f}""")