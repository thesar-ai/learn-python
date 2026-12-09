for i in range(1, 5):
    for j in range(i):
        print("*", end="")
    print()

# end="" jangan dipusingin itu intinya supaya ga pindah baris

# penjelasan kode :
# pertama i in range 1, 5 berarti i nya itu 1-4 yang dimana di kasus ini artinya ada 4 line bintang outputnya. nah nilai i di putaran j pertama = 1, maka in range(i) nya sama dengan in range(1). jadi dia ngeprint * 1 kali karena di putaran j pertama i masih 1. dst?