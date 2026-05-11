#include <iostream>
#include <cstdlib>
#include <cmath>   

int main() {
    int intNumber;
    double doubleNumber;

    std::cout << "¬вед≥ть ц≥ле число: ";
    std::cin >> intNumber;
    std::cout << "јбсолютне значенн€: " << abs(intNumber) << std::endl;

    std::cout << "¬вед≥ть число з плаваючою комою: ";
    std::cin >> doubleNumber;
    std::cout << "јбсолютне значенн€: " << fabs(doubleNumber) << std::endl;

    return 0;
}
