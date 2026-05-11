import java.util.Scanner;

public class Main3 {

    // константа
    public static final int N = 4;

    // функція для обчислення y
    public static double f(double x) {
        double y = Math.abs(x * x - Math.cbrt((1.0 / N) * Math.abs(x)));
        return y;
    }

    public static void main(String[] args) {

        Scanner sc = new Scanner(System.in);

        double start, end, step;

        System.out.print("Введіть початок інтервалу: ");
        start = sc.nextDouble();

        System.out.print("Введіть кінець інтервалу: ");
        end = sc.nextDouble();

        System.out.print("Введіть крок: ");
        step = sc.nextDouble();

        System.out.println("\n   x\t\t y");
        System.out.println("-----------------------");

        for (double x = start; x <= end; x += step) {
            double y = f(x);
            System.out.printf("%8.3f\t%8.5f\n", x, y);
        }

        sc.close();
    }
}