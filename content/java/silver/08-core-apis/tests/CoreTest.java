import static org.junit.jupiter.api.Assertions.*;

import java.time.LocalDate;
import org.junit.jupiter.api.Test;

class CoreTest {

    @Test
    void boxedEqualsForSmallCachedValues() {
        assertTrue(Core.boxedEquals(127, 127),
                "two 127 values should be equal");
    }

    @Test
    void boxedEqualsAboveTheIntegerCache() {
        // == would be false here: only -128..127 are cached.
        assertTrue(Core.boxedEquals(1000, 1000), "boxedEquals(1000, 1000) should be true: compare with equals, not ==");
    }

    @Test
    void boxedEqualsIsFalseForDifferentValues() {
        assertFalse(Core.boxedEquals(1, 2),
                "1 and 2 should not be equal");
    }

    @Test
    void safeUnboxReturnsTheValue() {
        assertEquals(7, Core.safeUnbox(7, -1),
                "should return the value 7 when it is not null");
    }

    @Test
    void safeUnboxHandlesNull() {
        assertEquals(-1, Core.safeUnbox(null, -1),
                "null should give the fallback: check for null before you unbox");
    }

    @Test
    void daysBetweenCountsForward() {
        assertEquals(10, Core.daysBetween(LocalDate.of(2026, 9, 1), LocalDate.of(2026, 9, 11)),
                "1 to 11 September should be 10: use ChronoUnit.DAYS.between(a, b)");
    }

    @Test
    void daysBetweenIsNegativeGoingBackwards() {
        assertEquals(-10, Core.daysBetween(LocalDate.of(2026, 9, 11), LocalDate.of(2026, 9, 1)),
                "going backwards should be -10: keep the order a, then b");
    }

    @Test
    void daysBetweenAcrossAMonth() {
        assertEquals(31, Core.daysBetween(LocalDate.of(2026, 1, 1), LocalDate.of(2026, 2, 1)),
                "1 January to 1 February should be 31: count whole days");
    }

    @Test
    void addWeeksReturnsANewDate() {
        LocalDate start = LocalDate.of(2026, 9, 24);
        assertEquals(LocalDate.of(2026, 10, 8), Core.addWeeks(start, 2),
                "2 weeks after 24 September should be 8 October: use plusWeeks");
        assertEquals(LocalDate.of(2026, 9, 24), start,
                "start should not change: LocalDate is immutable, so return the new date");
    }

    @Test
    void recordAccessorsHaveNoGetPrefix() {
        Core.Point p = new Core.Point(3, 4);
        assertEquals(3, p.x(),
                "x() should return the first component: declare record Point(int x, int y)");
        assertEquals(4, p.y(),
                "y() should return the second component");
    }

    @Test
    void recordEqualityIsByValue() {
        assertEquals(new Core.Point(1, 2), new Core.Point(1, 2),
                "two points with the same values should be equal: declare Point as a record");
    }

    @Test
    void recordMethod() {
        assertEquals(5.0, new Core.Point(3, 4).distanceFromOrigin(), 0.0001,
                "the distance to (3, 4) should be 5.0: use Math.sqrt(x * x + y * y)");
    }
}
