""" Nama    : Akbar Maulana
    NIM     : 2505932
    Kelas   : 1A
"""

#1
def fibo(n):
    if n <= 0:
        return
    a, b = 0, 1
    for i in range(n):
        print(a, end=" ")
        a, b = b, a + b
print("=== Program Deret Fibonacci ===")
fibo(5)

#2 
def volumetabung(jarijari, tinggi):
    phi = 22/7
    r = jarijari
    luasalas = phi * r * r 
    volume = luasalas * tinggi
    return volume

result = volumetabung(7, 15)
print("\n \n=== Program Volume Tabung ===")
print(f"Volume Tabungnya adalah {result} cm^3")

#3
def jumlahtotal(list):
    return sum(list)

def rerata(list):
    return jumlahtotal(list) / len(list)


def main():
    print("\n=== Program Penghitungan ===")
    inputangka = input("Masukkan angka dipisah koma(ex: 1,1,1,1,1): ")
    angka = [int(i.strip()) for i in inputangka.split(',')]

    total = jumlahtotal(angka)
    rata = rerata(angka)

    print(f"Total = {total}")
    print(f"Rata-rata = {total} / {len(angka)} = {rata}")

main()