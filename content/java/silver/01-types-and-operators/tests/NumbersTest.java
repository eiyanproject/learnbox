import static org.junit.jupiter.api.Assertions.*;

import org.junit.jupiter.api.Test;

class NumbersTest {

    @Test
    void averageDoesNotTruncate() {
        assertEquals(4.5, Numbers.averageOf(7, 2), 0.0001,
                "averageOf(7, 2) should be 4.5: divide by 2.0, because dividing by 2 drops the fraction");
    }

    @Test
    void averageOfEvenSum() {
        assertEquals(5.0, Numbers.averageOf(4, 6), 0.0001,
                "averageOf(4, 6) should be 5.0: add the two numbers, then divide by 2.0");
    }

    @Test
    void averageOfNegatives() {
        assertEquals(-2.5, Numbers.averageOf(-2, -3), 0.0001,
                "averageOf(-2, -3) should be -2.5: keep the fraction by dividing by 2.0");
    }

    @Test
    void narrowingKeepsSmallValues() {
        assertEquals(42, Numbers.narrow(42L),
                "a small value should come through unchanged: cast it with (int)");
    }

    @Test
    void narrowingDiscardsTheHighBits() {
        // 2^32 + 7 truncated into an int is 7: the top bits are simply dropped.
        assertEquals(7, Numbers.narrow(4294967303L),
                "narrow(4294967303L) should be 7: cast with (int), which drops the high bits");
    }

    @Test
    void overflowWrapsInsteadOfThrowing() {
        assertEquals(Integer.MIN_VALUE, Numbers.overflowed(),
                "overflowed() should return Integer.MAX_VALUE + 1, which wraps to Integer.MIN_VALUE");
    }

    @Test
    void evenNumbers() {
        assertTrue(Numbers.isEven(0),
                "0 is even: isEven(0) should be true");
        assertTrue(Numbers.isEven(2),
                "2 is even: isEven(2) should be true");
        assertFalse(Numbers.isEven(3),
                "3 is odd: isEven(3) should be false");
    }

    @Test
    void evenWorksForNegatives() {
        // -3 % 2 is -1 in Java, so a test against 1 would be wrong here.
        assertTrue(Numbers.isEven(-4),
                "-4 is even: isEven(-4) should be true");
        assertFalse(Numbers.isEven(-3),
                "-3 is odd: isEven(-3) should be false (-3 % 2 is -1, so compare with 0)");
    }

    @Test
    void nextLetterAdvancesTheCharacter() {
        assertEquals('b', Numbers.nextLetter('a'),
                "the letter after a is b: add 1 and cast back to char");
        assertEquals('Z', Numbers.nextLetter('Y'),
                "the letter after Y is Z: add 1 and cast back to char");
    }
}
