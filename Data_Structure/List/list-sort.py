nilai = [80, 65, 90, 75, 85]

nilai.sort()   # men sort isi list dari terkecil (mengubah langsung isi si list)
print(nilai)

rapi = sorted(nilai)   # sorted itu dia bikin list baru (bisa di return)
print(rapi)
# Bisa juga langsung (tapi ga kesimpan)
print(sorted(nilai))

nilai.sort(reverse=True)   # reverse=True untuk sort dari besar ke kecil
print(nilai)

rapi2 = sorted(nilai, reverse=True)   # reverse=True versi sorted
print(rapi2)