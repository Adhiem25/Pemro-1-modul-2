PI = 22.0 / 7.0

while True:
    try:
        jari_jari, tinggi = map(float, input().split())

        volume = PI * jari_jari * jari_jari * tinggi
        luas = 2 * PI * jari_jari * (jari_jari + tinggi)
        keliling = 2 * PI * jari_jari

        print(f"Volume = {volume:.2f}")
        print(f"Luas = {luas:.2f}")
        print(f"Keliling = {keliling:.2f}\n")

    except EOFError:
        break
