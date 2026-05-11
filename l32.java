import java.util.Scanner;

public class l32 {
    public static void main(String[] args) {
        Scanner scanner = new Scanner(System.in);
        int sum = 0;

        System.out.println("Вводьте цілі числа:");

        while (sum <= 1000) {
            sum += scanner.nextInt();
        }

        System.out.println("Сума стала більшою за 1000. Кінцевий результат: " + sum);
        scanner.close();
    }
}