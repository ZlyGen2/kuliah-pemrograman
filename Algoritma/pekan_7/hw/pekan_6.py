ipk = float(input("Masukkan IPK Anda: "))

if ipk >= 3.5:
    print("Mendapatkan beasiswa! 50% biaya kuliah ditanggung.")
elif ipk >= 3.0:
    print("Mendapatkan beasiswa! 25% biaya kuliah ditanggung.")
elif ipk >= 2.5:
    print("Mendapatkan beasiswa! 10% biaya kuliah ditanggung.")
else:
    print("Tidak mendapatkan beasiswa. Biaya kuliah ditanggung sendiri.")