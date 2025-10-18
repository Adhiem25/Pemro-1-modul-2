#include <stdio.h>

int main() {
    int a, b, i, j, x, y;
    double hasil;
    while (scanf("%d %d %d %d %d %d", &a, &b, &i, &j, &x, &y) == 6){
        hasil = (a - b) * ((double)i / j) - (x + y);
        printf("%.3f\n\n", hasil);
    }

    return 0;
}