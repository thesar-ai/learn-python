data = [("Thesar", 170), ("Drake", 183), ("LeBron", 203)]   # list berisi tuple

for i in data:
    print(i)

print()

# versi unpacking

for nama, tinggi in data:
    print(f"{nama}: {tinggi}")