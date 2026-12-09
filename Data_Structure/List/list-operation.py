a = [10, 20, 30]

a[0] = 11 #mengubah nilai di index
print(a[0])

a.append(40) #nambah nilai di akhir (kayak pushback)
print(a[3])

a.insert(0, 5) #nambah 5 ke index 0 (versi advanced append)
print(a[0])

a.remove(5) #menhapus (berdasarkan nilai)

del a[3] #hapus (berdasarkan index)