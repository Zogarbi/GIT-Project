import java.util.Scanner;

public class l24 {
    public static void main(String[] args) {
        Scanner scanner = new Scanner(System.in);
        int count = 0;
        double num;

        do {
            System.out.print("Введіть число: ");
            num = scanner.nextDouble();
            count++;
        } while (num >= 0);

        System.out.println("Кількість введених чисел: " + count);
    }
}