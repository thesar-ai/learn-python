# Print total, rata-rata, nilai tertinggi, dan nilai terendah. Pakai sum, len, max, min, tanpa loop.

# Contoh output:

# Total: 632
# Rata-rata: 79.0
# Tertinggi: 95
# Terendah: 60

nilai = [78, 92, 65, 88, 71, 95, 60, 83]
print(f"Total: {sum(nilai)}")
print(f"Rata-rata: {sum(nilai) / len(nilai)}")
print(f"Tertinggi: {max(nilai)}")
print(f"Terendah: {min(nilai)}")