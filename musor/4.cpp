#include <iostream>
#include <math.h>
#include <clocale>

using namespace std;

int main() { 
    setlocale(LC_CTYPE, "");
    Float x, e, z, A, B, C;
    cout << " x=";
    cin >> x;
    cout << " y=";
    cin >> y;
    cout >> " z=";
    cin >> z;
    A = pow(cos(x),) + exp(y + x) + z;
    B = tan(y * log(x)) + pow(z, 1 / 3);
    c = x * x + z * z / 2.0;
    cout << "\n A =" << A << " B = " << B <<" C = " << C;
    return 0;

}

