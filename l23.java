import java.util.Scanner;

public class l23 {
    public static void main(String[] args) {

        Scanner sc = new Scanner(System.in);

        System.out.println("Введіть невід’ємні числа (від’ємне — вихід):");

        while (true) {
            int num = sc.nextInt();

            if (num < 0) {
                break;
            }

            for (int i = 10; i < num; i++) {
                System.out.print("*");
            }
            System.out.println();
        }

        sc.close();
    }
}