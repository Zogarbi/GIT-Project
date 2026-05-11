#include <iostream>
#include <math.h>
#include <windows.h>
#include <locale>
#include <cmath>

using namespace std;

int main() {
    SetConsoleOutputCP(1251)
    setlocale(LC_CTYPE, "");
    double x = 0, y;
    double a = 1;
    double b = 5;

    while (x < b) {
        x += 0.5;
        y = a * sin(x);
        if (x == 2) {
            cout << "y = " << y << "\n";
        }
        cout << "x = " << x << " y = " << y << "\n";
    }

    return 0;
}
