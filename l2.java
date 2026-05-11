public class l2 {
    public static void main(String[] args) {
        double start = -20;
        double end = 20;
        double step = 1;

        System.out.println("x\t\ty(x)");

        for (double x = start; x <= end; x += step) {
            double y = Math.exp(x) + 2 * Math.tan(Math.abs(x - 1));
            System.out.printf("%.2f\t\t%.5f%n", x, y);
        }
    }
}