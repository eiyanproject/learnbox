import static org.junit.jupiter.api.Assertions.*;

import org.junit.jupiter.api.Test;

class SafeTest {

    @Test
    void parsesAValidNumber() {
        assertEquals(42, Safe.parseOrDefault("42", -1),
                "\"42\" should parse to 42: use Integer.parseInt");
    }

    @Test
    void fallsBackOnRubbish() {
        assertEquals(-1, Safe.parseOrDefault("twelve", -1),
                "text that is not a number should give the fallback: catch NumberFormatException");
    }

    @Test
    void fallsBackOnNullAndEmpty() {
        assertEquals(0, Safe.parseOrDefault("", 0),
                "an empty string should give the fallback");
        assertEquals(0, Safe.parseOrDefault(null, 0),
                "null should give the fallback");
    }

    @Test
    void divides() {
        assertEquals(3, Safe.divide(7, 2), "divide(7, 2) should be 3: use integer division");
    }

    @Test
    void divideByZeroThrows() {
        assertThrows(ArithmeticException.class, () -> Safe.divide(1, 0),
                "dividing by zero should throw ArithmeticException");
    }

    @Test
    void describeReturnsOkWhenNothingIsThrown() {
        assertEquals("ok", Safe.describe(() -> {}),
                "describe should return ok when nothing is thrown");
    }

    @Test
    void describeCatchesTheSpecificTypeFirst() {
        assertEquals("bad argument", Safe.describe(() -> {
            throw new IllegalArgumentException("no");
        }), "an IllegalArgumentException should give bad argument: catch it first");
    }

    @Test
    void describeFallsBackForOtherExceptions() {
        assertEquals("failed", Safe.describe(() -> {
            throw new IllegalStateException("no");
        }), "any other exception should give failed: add a catch for RuntimeException");
    }

    @Test
    void numberFormatExceptionIsAnIllegalArgumentException() {
        // NumberFormatException extends IllegalArgumentException, so the
        // narrower catch wins - which is why order matters.
        assertEquals("bad argument", Safe.describe(() -> Integer.parseInt("x")),
                "NumberFormatException is an IllegalArgumentException, so the result should be bad argument");
    }

    @Test
    void resourcesCloseInReverseOrderOfDeclaration() {
        assertEquals("B,A", Safe.closeOrder(),
                "expected B,A: declare A then B in try (...), and record each name in close()");
    }
}
