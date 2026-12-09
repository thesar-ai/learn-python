buah = []

while True:
    kata = input("Nama Buah: ")

    if kata == "selesai":
        break
    else:
        buah.append(kata)

print(f"Daftar buah: {buah}")
print(f"Jumlah: {len(buah)}")