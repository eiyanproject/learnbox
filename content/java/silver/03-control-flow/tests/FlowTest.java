import static org.junit.jupiter.api.Assertions.*;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;

class FlowTest {

    @ParameterizedTest
    @CsvSource({"100,A", "90,A", "89,B", "80,B", "79,C", "70,C", "69,D", "60,D", "59,F", "0,F"})
    void gradeBoundaries(int score, String expected) {
        assertEquals(expected, Flow.grade(score),
                "wrong grade for score " + score + ": check the boundaries, highest first");
    }

    @ParameterizedTest
    @CsvSource({"1,weekday", "5,weekday", "6,weekend", "7,weekend", "0,invalid", "8,invalid"})
    void dayTypes(int day, String expected) {
        assertEquals(expected, Flow.dayType(day),
                "wrong type for day " + day + ": 1-5 weekday, 6-7 weekend, others invalid");
    }

    @Test
    void firstMultipleFindsIt() {
        assertEquals(4, Flow.firstMultiple(new int[] {3, 4, 6}, 2),
                "should return 4, the first value that 2 divides: return as soon as you find one");
    }

    @Test
    void firstMultipleReturnsTheFirstNotTheSmallest() {
        assertEquals(6, Flow.firstMultiple(new int[] {6, 4}, 2),
                "should return 6, the earliest match and not the smallest");
    }

    @Test
    void firstMultipleWhenNoneMatch() {
        assertEquals(-1, Flow.firstMultiple(new int[] {1, 3, 5}, 2),
                "should return -1 when no value is divisible by n");
    }

    @Test
    void firstMultipleOfAnEmptyArray() {
        assertEquals(-1, Flow.firstMultiple(new int[] {}, 3),
                "should return -1 for an empty array");
    }

    @Test
    void countdownFromThree() {
        assertEquals("3,2,1", Flow.countdown(3),
                "countdown(3) should be 3,2,1");
    }

    @Test
    void countdownFromOne() {
        assertEquals("1", Flow.countdown(1),
                "countdown(1) should be 1, with no comma");
    }

    @Test
    void countdownHasNoTrailingSeparator() {
        assertFalse(Flow.countdown(5).endsWith(","), "expected no comma at the end: add the comma between items");
    }

    @Test
    void countdownFromZeroIsEmpty() {
        assertEquals("", Flow.countdown(0),
                "countdown(0) should be an empty string");
        assertEquals("", Flow.countdown(-2),
                "countdown of a negative number should be an empty string");
    }
}
