import java.util.Scanner;

public class Main1 {
    public static void main(String[] args) {

        Scanner input = new Scanner(System.in);

        // вводимо числа
        System.out.println("Введіть перше число:");
        double a = input.nextDouble();

        System.out.println("Введіть друге число:");
        double b = input.nextDouble();

        System.out.println("Введіть значення R:");
        double r = input.nextDouble();

        // середнє арифметичне R-степенів
        double stepA = Math.pow(a, r);
        double stepB = Math.pow(b, r);
        double arithmetic = (stepA + stepB) / 2;

        System.out.println("Середнє арифметичне R-степенів = " + arithmetic);

        // середнє геометричне
        double dob = a * b;

        if (dob < 0) {
            System.out.println("Помилка: не можна знайти корінь");
        } else {
            double geometric = Math.sqrt(dob);
            System.out.println("Середнє геометричне = " + geometric);
        }

    }
}