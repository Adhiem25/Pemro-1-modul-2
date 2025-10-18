import math

tinggi = int(input("Masukkan tinggi (cm): "))
sisi_miring = int(input("Masukkan sisi miring (cm): "))
alas = int(math.sqrt((sisi_miring * sisi_miring) - (tinggi * tinggi)))
keliling = alas + tinggi + sisi_miring
luas = (alas * tinggi) // 2  
print(f"Alas = {alas} cm")
print(f"Tinggi = {tinggi} cm")
print(f"Keliling = {keliling} cm")
print(f"Luas = {luas} cm^2\n")

tinggi = int(input("Masukkan tinggi (cm): "))
sisi_miring = int(input("Masukkan sisi miring (cm): "))
alas = int(math.sqrt((sisi_miring * sisi_miring) - (tinggi * tinggi)))
keliling = alas + tinggi + sisi_miring
luas = (alas * tinggi) // 2  
print(f"Alas = {alas} cm")
print(f"Tinggi = {tinggi} cm")
print(f"Keliling = {keliling} cm")
print(f"Luas = {luas} cm^2")
