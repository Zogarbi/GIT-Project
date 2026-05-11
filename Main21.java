public class Main21 {
    public static void main(String[] args) {
        System.out.println("Табулювання функції y(x) = e^x + 2tg(|x-1|)");
        System.out.println("x\t\t y(x)");
        System.out.println("----------------------");
        
        for (double x = -0.5; x <= 0.5; x += 0.2) {
            
            double roundedX = Math.round(x * 10) / 10.0;
            double y = Math.exp(roundedX) + 2 * Math.tan(Math.abs(roundedX - 1));
            System.out.printf("%.1f\t\t %.4f%n", roundedX, y);
        }
    }
}