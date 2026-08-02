angka = int(input("Masukan angka:"))
count = 1
hasil = 0
persamaan = ""
while count <= angka:
   hasil += count
   if count == 1:
    persamaan = str(count)
   else:
    persamaan = persamaan + "+" + str(count)
   count += 1 
print(persamaan + "=" + str(hasil))
print("hasil penjumlahan adalah:",hasil)