#include <iostream> 
#include <windows.h>
#include <math.h>
#include <locale>

using namespace std;

int main() {

    SetConsoleOutputCP(1251)

    double x, y;
    int k;

    std::cout << "Введіть координати точки (x, y): ";
    std::cin >> x >> y;

    if (x == 0 && y == 0) {
        std::cout << "Точка знаходиться в початку координат." << std::endl;
    }
    else if (x == 0) {
        std::cout << "Точка знаходиться на осі Y." << std::endl;
    }
    else if (y == 0) {
        std::cout << "Точка знаходиться на осі X." << std::endl;
    }
    else {
        if (x > 0 && y > 0) {
            k = 1;
        }
        else if (x < 0 && y > 0) {
            k = 2;
        }
        else if (x < 0 && y < 0) {
            k = 3;
        }
        else if (x > 0 && y < 0) {
            k = 4;
        }
        std::cout << "Точка знаходиться в " << k << "-й чверті." << std::endl;
    }

    return 0;
}
