import random

angka_rahasia = random.randint(1, 10)

print("=== Game Tebak Angka ===")
print("Tebak angka dari 1 sampai 10")

tebakan = int(input("Masukkan tebakan kamu: "))

if tebakan == angka_rahasia:
    print("Selamat! Tebakan kamu benar")
else:
    print("Salah!")
    print("Angka yang benar adalah:", angka_rahasia)