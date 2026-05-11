import java.util.Scanner;

public class l35 {
    public static void main(String[] args) {
        Scanner scanner = new Scanner(System.in);
        
        System.out.println("Введіть числа через пробіл (наприклад: 5 -25 10.5 текст) і натисніть Enter:");
        String inputLine = scanner.nextLine();
        
        String[] inputArgs = inputLine.split("\\s+");
        int count = 0;

        for (String arg : inputArgs) {
            if (arg.isEmpty()) continue;
            
            try {
                double number = Double.parseDouble(arg);
                
                if (number >= -20 && number <= 20) {
                    count++;
                }
            } catch (NumberFormatException e) {
            }
        }

        System.out.println("Кількість чисел у діапазоні [-20; 20]: " + count);
        
        scanner.close();
    }
}