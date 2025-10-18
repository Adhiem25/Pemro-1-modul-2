#include <stdio.h>
#include <math.h>

int main() {
    int tinggi, sisi_miring;
    int alas, keliling, luas;

    while (scanf("%d %d", &tinggi, &sisi_miring) == 2) {
        alas = (int)sqrt((sisi_miring * sisi_miring) - (tinggi * tinggi));
        keliling = alas + tinggi + sisi_miring;
        luas = (alas * tinggi) / 2;
        printf("Alas = %d cm\n", alas);
        printf("Tinggi = %d cm\n", tinggi);
        printf("Keliling = %d cm\n", keliling);
        printf("Luas = %d cm^2\n\n", luas);
    }

    return 0;
}