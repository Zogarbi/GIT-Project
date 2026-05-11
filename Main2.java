public class Main2 {

    public static void main(String[] args) {

        // змінні
        double x = -4.5;
        double y = 0.75;
        double z = 0.845;

        double A, B;

        // обчислення A
        A = Math.cbrt(Math.pow(8 + Math.abs(x - y) + 1, 2)) / (Math.pow(x, 2) + Math.pow(y, 2) + 2);

        // обчислення B
        B = Math.exp(Math.abs(x - y)) * Math.pow(Math.pow(Math.tan(z), 2) + 1, x);

        // вивід результату (заміна крапки на кому)
        System.out.println("A = " + String.valueOf(A).replace('.', ','));
        System.out.println("B = " + String.valueOf(B).replace('.', ','));
    }
}
