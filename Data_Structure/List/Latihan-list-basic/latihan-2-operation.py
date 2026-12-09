# Soal 1. Bikin buah = ["apel", "jeruk", "mangga"], lalu urut:

# Ubah "jeruk" jadi "pisang"
# Tambah "durian" di akhir
# Sisipkan "melon" di paling depan
# Hapus "apel" pakai remove
# Print list-nya

buah = ["apel", "jeruk", "mangga"]
buah[1] = "pisang"
buah.append("durian")
buah.insert(0, "melon")
buah.remove("apel")
print(buah)