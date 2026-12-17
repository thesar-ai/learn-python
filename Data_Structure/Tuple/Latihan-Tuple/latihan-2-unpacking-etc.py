# Print nama: tinggi per baris, lalu total dan rata-rata (:.2f). Target: Total: 556, Rata-rata: 185.33.

data = [("Thesar", 170), ("Drake", 183), ("LeBron", 203)]
total = 0

for nama, tinggi in data:
    print(f"{nama}: {tinggi}")
    total += tinggi

print(f"Total: {total}")
print(f"Rata-rata: {total / len(data):.2f}")


