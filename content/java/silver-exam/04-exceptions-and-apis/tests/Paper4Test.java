import static org.junit.jupiter.api.Assertions.*;

import java.time.DateTimeException;
import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;

class Paper4Test {

    @Test
    void theReturnInFinallyWins() {
        assertEquals(2, Paper4.finallyWins(),
                "a return in finally replaces the one from try");
    }

    @Test
    void classifyNamesTheException() {
        assertEquals("IllegalStateException", Paper4.classify(() -> {
            throw new IllegalStateException();
        }), "expected IllegalStateException: return the class name of what was thrown");
    }

    @Test
    void classifyReportsNoneWhenNothingIsThrown() {
        assertEquals("none", Paper4.classify(() -> {}), "expected none: this action throws nothing");
    }

    @Test
    void classifyDistinguishesTheSubclass() {
        // NumberFormatException extends IllegalArgumentException, but its own
        // simple name is what should come back.
        assertEquals("NumberFormatException", Paper4.classify(() -> Integer.parseInt("x")),
                "expected NumberFormatException: report the actual class, not a parent");
    }

    @Test
    void classifyCatchesArithmetic() {
        assertEquals("ArithmeticException", Paper4.classify(() -> {
            int unused = 1 / 0;
        }), "expected ArithmeticException: return the class name of what was thrown");
    }

    @Test
    void sumsTwoValues() {
        assertEquals(Integer.valueOf(5), Paper4.sumOrNull(2, 3), "sumOrNull(2, 3) should be 5: add the two values");
    }

    @Test
    void sumWithANullReturnsNull() {
        assertNull(Paper4.sumOrNull(null, 3), "sumOrNull(null, 3) should be null: check the values before you add them");
        assertNull(Paper4.sumOrNull(2, null), "sumOrNull(2, null) should be null: check both values");
    }

    @Test
    void sumWorksAboveTheIntegerCache() {
        assertEquals(Integer.valueOf(2000), Paper4.sumOrNull(1000, 1000),
                "sumOrNull(1000, 1000) should be 2000: large values must add the same way as small ones");
    }

    @ParameterizedTest
    @CsvSource({"2024,true", "2000,true", "2023,false", "1900,false", "2026,false"})
    void leapYears(int year, boolean expected) {
        assertEquals(expected, Paper4.isLeap(year),
                "isLeap(" + year + ") should be " + expected + ": check the leap year rule, including centuries");
    }

    @Test
    void monthNames() {
        assertEquals("JANUARY", Paper4.monthName(1), "monthName(1) should be JANUARY, in capitals");
        assertEquals("DECEMBER", Paper4.monthName(12), "monthName(12) should be DECEMBER, in capitals");
    }

    @Test
    void invalidMonthThrows() {
        assertThrows(DateTimeException.class, () -> Paper4.monthName(13),
                "monthName(13) should throw DateTimeException: check months above 12");
        assertThrows(DateTimeException.class, () -> Paper4.monthName(0),
                "monthName(0) should throw DateTimeException: check months below 1");
    }
}
