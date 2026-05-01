def bubble_sort(arr):
    n = len(arr)
    for i in range(n):
        for j in range(0, n - i - 1):
            if arr[j] < arr[j + 1]:  # diubah jadi <
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    return arr

# INPUT JUMLAH DATA
n = int(input("Masukan jumlah data : "))
data = []

# INPUT SATU PERSATU
for i in range(n):
    angka = int(input(f"Masukan angka ke-{i+1} : "))
    data.append(angka)

print("Data Sebelum Sorting :", data)

# PROSES
hasil = bubble_sort(data)
print("Data Setelah Sorting :", hasil)