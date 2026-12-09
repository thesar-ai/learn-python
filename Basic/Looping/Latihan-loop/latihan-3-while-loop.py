nama = input("Masukkan nama anda: ")

while True:
    nilai = int(input("Masukkan nilai anda: "))

    if 0 <= nilai <= 100:
        break

    print("Nilai tidak valid silahkan coba lagi!")

if nilai >= 85:
    grade = "A"
elif nilai >= 70:
    grade = "B"
elif nilai >= 55:
    grade = "C"
else:
    grade = "D"

print(f"{nama}, nilai lo {nilai}, grade: {grade}")


# intinya while true itu loop selalu jalan dan hanya break yg bisa bikin stop