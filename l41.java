import java.util.Scanner;

public class l41 {

    
    public static double calculateY(double x, double a, double b) {
        
    
        if (x < -0.0000001) {
            return Math.abs(x + Math.cos(x));
            
        } else if (Math.abs(x) <= 0.0000001) { 
            return a * Math.pow(b, 3) - Math.pow(a, 3) * b;
            
        } else if (x > 0.0000001 && x <= 1) {  
            return Math.tan(x + Math.PI);
            
        } else {                              
            return Math.pow(Math.sin(x), 3);
        }
    }

    public static void main(String[] args) {
        Scanner scanner = new Scanner(System.in);

       
        System.out.print("Введіть початок відрізка a: ");
        double a = scanner.nextDouble();

        System.out.print("Введіть кінець відрізка b: ");
        double b = scanner.nextDouble();

        if (a >= b) {
            System.out.println("Помилка: границя 'a' має бути меншою за 'b'.");
            scanner.close();
            return;
        }

        
        int n = 20;
        double h = (b - a) / n;

        
        double minX = a;
        double maxX = a;
        double minY = calculateY(a, a, b);
        double maxY = calculateY(a, a, b);

        System.out.println("-------------------------");
        System.out.printf("| %-8s | %-10s |\n", "x", "y = f(x)");
        System.out.println("-------------------------");

        
        for (int i = 0; i <= n; i++) {
            
            double x = a + i * h;
            double y = calculateY(x, a, b);

            
            System.out.printf("| %-8.4f | %-10.4f |\n", x, y);

           
            if (y < minY) {
                minY = y;
                minX = x;
            }

            
            if (y > maxY) {
                maxY = y;
                maxX = x;
            }
        }
        System.out.println("-------------------------");

        
        System.out.printf("Найменше значення: y = %.4f при x = %.4f\n", minY, minX);
        System.out.printf("Найбільше значення: y = %.4f при x = %.4f\n", maxY, maxX);

        scanner.close();
    }
}