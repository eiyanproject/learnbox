public class Numbers {

    // Divide by 2.0, not 2, so the fraction is kept.
    public static double averageOf(int a, int b) {
        return (a + b) / 2.0;
    }

    // The cast is required: a long may not fit in an int.
    public static int narrow(long value) {
        return (int) value;
    }

    // This wraps round to Integer.MIN_VALUE. Java throws no exception.
    public static int overflowed() {
        return Integer.MAX_VALUE + 1;
    }

    // Compare with 0: a negative odd number has remainder -1, not 1.
    public static boolean isEven(int n) {
        return n % 2 == 0;
    }

    // c + 1 is an int, so cast it back to char.
    public static char nextLetter(char c) {
        return (char) (c + 1);
    }

    public static void main(String[] args) {
        System.out.println(averageOf(7, 2));
        System.out.println(overflowed());
    }
}
