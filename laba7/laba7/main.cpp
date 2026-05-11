
#include <iostream> 
#include <windows.h>
#include <math.h>

using namespace std;

char categorizeGrade(int grade) {
    if (grade >= 90) {
        return 'A';
    }
    else if (grade >= 80) {
        return 'B';
    }
    else if (grade >= 70) {
        return 'C';
    }
    else if (grade >= 60) {
        return 'D';
    }
    else {
        return 'E';
    }
}

char detailedCategorizeGrade(int grade) {
    if (grade >= 80 && grade < 90) {
        return (grade >= 85) ? 'B' : 'C';
    }
    else if (grade >= 60 && grade < 70) {
        return (grade >= 65) ? 'D' : 'E';
    }
    else {
        return categorizeGrade(grade);
    }
}

int main() {
    SetConsoleCP(65001);
    SetConsoleOutputCP(65001);
    int grade;
    cout << "Введіть оцінку: ";
    cin >> grade;

    char category = detailedCategorizeGrade(grade);
    cout << "Категорія оцінки: " << category << endl;

    return 0;
}
