mahasiswa = {"nama": "Thesar", "semester": 3, "umur": 20}

print("nama" in mahasiswa)      # True
print("Budi" in mahasiswa)      # False (Budi itu value, bukan key)
print("alamat" in mahasiswa)    # False
print(mahasiswa.items())