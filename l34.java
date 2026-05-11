import java.util.Scanner;

public class l34 {
    public static void main(String[] args) {
        Scanner scanner = new Scanner(System.in);

        System.out.print("Введіть кількість чисел: ");
        int n = scanner.nextInt();

        if (n <= 0) {
            System.out.println("Кількість чисел має бути більшою за нуль.");
            scanner.close();
            return;
        }

        System.out.println("Введіть " + n + " чисел:");
        
       
        int min = scanner.nextInt();

       
        for (int i = 1; i < n; i++) {
            int current = scanner.nextInt();
            if (current < min) {
                min = current;
            }
        }

        System.out.println("Найменше число: " + min);
        scanner.close();
    }
}