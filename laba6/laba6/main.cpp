#include <iostream> 
#include <windows.h>
#include <math.h>

using namespace std;

int main() {

    SetConsoleCP(65001);
    SetConsoleOutputCP(65001);

    int score;
    cout << "Введіть кількість балів за 100-бальною шкалою: ";
    cin >> score;

    
    string national_grade;
    if (score >= 90) national_grade = "Відмінно";
    else if (score >= 75) national_grade = "Добре";
    else if (score >= 60) national_grade = "Задовільно";
    else national_grade = "Незадовільно";

    
    char letter_grade;
    if (score >= 90) letter_grade = 'A';
    else if (score >= 80) letter_grade = 'B';
    else if (score >= 70) letter_grade = 'C';
    else if (score >= 60) letter_grade = 'D';
    else letter_grade = 'E';

    cout << "Національна оцінка: " << national_grade << endl;
    cout << "Оцінка за шкалою A, B, C, D, E: " << letter_grade << endl;

    return 0;
}
