nama = input("Siapa nama anda? ")
nilai = int(input("Berapa nilai anda? "))

if nilai > 100:
    nilai = int(input("Nilai tidak valid, silahkan masukkan nilai asli anda! "))

if nilai >= 85:
    grade = "A"
elif nilai >= 70:
    grade = "B"
elif nilai >= 55:
    grade = "C"
else:
    grade = "D"

print(f"{nama}, nilai lo {nilai}, grade: {grade}")