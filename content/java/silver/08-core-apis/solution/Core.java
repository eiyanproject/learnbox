import java.time.LocalDate;
import java.time.temporal.ChronoUnit;

public class Core {

    // equals compares values. == fails outside the Integer cache.
    public static boolean boxedEquals(Integer a, Integer b) {
        return a.equals(b);
    }

    // Check for null before the value is unboxed.
    public static int safeUnbox(Integer value, int fallback) {
        return value == null ? fallback : value;
    }

    public static long daysBetween(LocalDate a, LocalDate b) {
        return ChronoUnit.DAYS.between(a, b);
    }

    // LocalDate is immutable: plusWeeks returns a new date.
    public static LocalDate addWeeks(LocalDate date, int weeks) {
        return date.plusWeeks(weeks);
    }

    public record Point(int x, int y) {
        public double distanceFromOrigin() {
            return Math.sqrt(x * x + y * y);
        }
    }

    public static void main(String[] args) {
        System.out.println(new Point(3, 4).distanceFromOrigin());
    }
}
