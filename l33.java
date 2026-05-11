import java.util.Scanner;

public class l33 {
    public static void main(String[] args) {
        Scanner scanner = new Scanner(System.in);
        
        System.out.println("Введіть дійсні числа через пробіл (наприклад: 2.5 3.1 10) і натисніть Enter:");
        
        String inputLine = scanner.nextLine();
        
        String[] inputArgs = inputLine.split("\\s+");
        
        double sum = 0.0;

        for (String arg : inputArgs) {
            if (arg.isEmpty()) continue; 
            
            try {
                sum += Double.parseDouble(arg);
            } catch (NumberFormatException e) {
                System.out.println("Пропущено нечислове значення: " + arg);
            }
        }

        System.out.println("Сума дійсних чисел: " + sum);
        scanner.close();
    }
}