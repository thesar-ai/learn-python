# Contoh Input:
# Nilai: 80
# Nilai: 90
# Nilai: 70
# Nilai: -1
# Jumlah: 3
# Rata-rata: 80.0
# Tertinggi: 90
# Terendah: 70

# Minta user input angka dan berhenti jika user mengetik -1

isi = []

while True:
    nilai = int(input("Nilai: "))

    if nilai == -1:
        break
    else:
        isi.append(nilai)

print(f"Jumlah: {len(isi)}")
print(f"Rata-rata: {sum(isi) / len(isi)}")
print(f"Tertinggi: {max(isi)}")
print(f"Terendah: {min(isi)}")