# Bikin list kosong genap = []. 
# Pakai for + range + append, isi dengan angka genap dari 1 sampai 20, lalu print.

genap = []

for i in range(1, 21): #bisa tanpa if jika pake (1, 21, 2)
    if i % 2 == 0:
        genap.append(i)

print(genap)