angka = int(input("Masukan angka untuk deret fibonacci:"))

awal = 0
setelah = 1
count = 1
penjumlahan = ""  
total = 0
while setelah <= angka:
    if count == 1:
        penjumlahan = str(setelah)
    else:
        penjumlahan = penjumlahan + "+" + str(setelah)
    total += setelah
    fibonacci = awal + setelah
    awal = setelah    
    setelah = fibonacci
    count += 1
print(penjumlahan + "=" + str(total))    