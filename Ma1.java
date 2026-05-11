import java.util.Scanner;

public class Ma1 {
    public static void main(String[] args) {

        Scanner input = new Scanner(System.in);

        System.out.print("Введіть перше число a: ");
        double a = input.nextDouble();

        System.out.print("Введіть друге число b: ");
        double b = input.nextDouble();

        System.out.print("Введіть значення r: ");
        double r = input.nextDouble();

        // середнє арифметичне r-степенів
        double arithmetic = (Math.pow(a, r) + Math.pow(b, r)) / 2;
        System.out.println("Середнє арифметичне r-степенів = " + arithmetic);

        // середнє геометричне
        if (a * b < 0) {
            System.out.println("Помилка: геометричне середнє не визначене для від'ємного добутку.");
        } else {
            double geometric = Math.sqrt(a * b);
            System.out.println("Середнє геометричне = " + geometric);
        }

        input.close();
    }
}