total = 0
data = 0
count = 1
print("masukan sejumlah angka untuk menemukan nilai rata-rata")
print("ketik 'berhenti' jika sudah selesai")
while True:
    nomor = input(f"masukan angka ke-{count}:")
    if nomor.lower() == "berhenti":
        break
    angka = float(nomor)
    total += angka
    data += 1
    count += 1
if data > 0:
     rata_rata = total/data    
     print(f"nilai rata-rata adalah:{rata_rata} ")