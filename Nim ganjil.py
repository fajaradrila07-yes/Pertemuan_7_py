def pangkat(a, b):
    hasil = 1
    for i in range(b):
        hasil *= a
        print(f"hasil {a} pangkat {i+1} adalah {hasil}")


def deret(n):
    a, b = 1, 1
    total = 0

    for i in range(n):
        suku = a / b

        if i % 2 == 0:
            total += suku
        else:
            total -= suku

        a, b = a + b, a + 2*b

    return total


while True:
    print("Nim Ganjil")
    print("1. A pangkat B")
    print("2. Hitung 1 - 2/3 + 5/8 - 13/21 + ...")
    print("0. keluar")

    pilihan = int(input("Masukkan : "))

    if pilihan == 1:
        a = int(input("masukan suatu bilangan bulat : "))
        b = int(input("masukan pangkat yang diinginkan : "))
        pangkat(a, b)

    elif pilihan == 2:
        print("\nMasukkan :", pilihan)
        n = int(input("Masukkan jumlah N : "))
        hasil = deret(n)
        print(hasil)

    elif pilihan == 0:
        break

    else:
        print("Pilihan tidak valid")