import java.util.Scanner;

public class l31 {
    public static void main(String[] args) {
        Scanner scanner = new Scanner(System.in);
        int sum = 0;
        int count = 0;

        System.out.println("Введіть оцінки (цілі числа від 2 до 5). Для завершення введіть 0:");

        while (true) {
            int grade = scanner.nextInt();
            
            if (grade == 0) {
                break;
            }
            
            if (grade >= 2 && grade <= 5) {
                sum += grade;
                count++;
            } else {
                System.out.println("Помилка: введіть оцінку від 2 до 5.");
            }
        }

        if (count > 0) {
            double average = (double) sum / count;
            System.out.println("Середня оцінка: " + average);
        } else {
            System.out.println("Жодної правильної оцінки не було введено.");
        }
        
        scanner.close();
    }
}