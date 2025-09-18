public class TwoDigitPrimes {
    public static boolean isPrime(int num) {
        for (int div = 2; div < num; div++) {
            if (num % div == 0) {
                return false;
            }
        }
        return true;
    }

    public static void main(String[] args) {
        System.out.println("Printing 2-digit prime numbers:");
        for (int val = 10; val < 100; val++) {
            if (isPrime(val)) {
                System.out.println(val);
            }
        }
    }
}
