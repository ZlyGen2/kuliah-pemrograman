# Input tinggi dan berat badan menggunakan float agar mendukung angka desimal
tinggi_badan = float(input("Masukkan tinggi badan (cm): "))
berat_badan = float(input("Masukkan berat badan (kg): "))

# Agar input tidak bernilai nol atau negatif
if tinggi_badan <= 0 or berat_badan <= 0:
    print("Tinggi dan berat badan harus lebih dari 0.")
else:
    # Konversi tinggi badan ke meter dan hitung IMT
    tinggi_badan_m = tinggi_badan / 100
    imt = berat_badan / (tinggi_badan_m ** 2)

    # Kategori IMT dan celah sudah di perbaiki
    if imt < 18.5:
        kategori = "Berat badan Anda kurang (underweight)."
    elif 18.5 <= imt < 25:
        kategori = "Berat badan Anda normal."
    elif 25 <= imt < 30:
        kategori = "Berat badan Anda berlebih (overweight)."
    else:
        kategori = "Berat badan Anda obesitas."

    print(f"IMT Anda {imt:.2f}. {kategori}")