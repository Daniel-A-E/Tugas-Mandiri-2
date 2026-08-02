angka = int(input("masukan nilai untuk faktorial:"))
count = 1

faktorial = 1
while count <= angka:
    faktorial = faktorial * count
    count += 1

print(f"faktorial dari {angka} adalah: {faktorial}")