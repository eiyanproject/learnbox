import static org.junit.jupiter.api.Assertions.*;

import org.junit.jupiter.api.Test;

class RomanTest {

    @Test
    void singleSymbols() {
        assertEquals("I", Roman.toRoman(1), "expected \"I\" from toRoman(1)");
        assertEquals("V", Roman.toRoman(5), "expected \"V\" from toRoman(5)");
        assertEquals("X", Roman.toRoman(10), "expected \"X\" from toRoman(10)");
        assertEquals("L", Roman.toRoman(50), "expected \"L\" from toRoman(50)");
        assertEquals("C", Roman.toRoman(100), "expected \"C\" from toRoman(100)");
        assertEquals("D", Roman.toRoman(500), "expected \"D\" from toRoman(500)");
        assertEquals("M", Roman.toRoman(1000), "expected \"M\" from toRoman(1000)");
    }

    @Test
    void addingUp() {
        assertEquals("III", Roman.toRoman(3), "expected \"III\" from toRoman(3)");
        assertEquals("VIII", Roman.toRoman(8), "expected \"VIII\" from toRoman(8)");
        assertEquals("MDCLXVI", Roman.toRoman(1666), "expected \"MDCLXVI\" from toRoman(1666)");
    }

    @Test
    void subtractivePairs() {
        assertEquals("IV", Roman.toRoman(4), "expected \"IV\" from toRoman(4)");
        assertEquals("IX", Roman.toRoman(9), "expected \"IX\" from toRoman(9)");
        assertEquals("XL", Roman.toRoman(40), "expected \"XL\" from toRoman(40)");
        assertEquals("XC", Roman.toRoman(90), "expected \"XC\" from toRoman(90)");
        assertEquals("CD", Roman.toRoman(400), "expected \"CD\" from toRoman(400)");
        assertEquals("CM", Roman.toRoman(900), "expected \"CM\" from toRoman(900)");
    }

    @Test
    void mixed() {
        assertEquals("XLIX", Roman.toRoman(49), "expected \"XLIX\" from toRoman(49)");
        assertEquals("MCMXCIV", Roman.toRoman(1994), "expected \"MCMXCIV\" from toRoman(1994)");
        assertEquals("MMXXIV", Roman.toRoman(2024), "expected \"MMXXIV\" from toRoman(2024)");
        assertEquals("MMMCMXCIX", Roman.toRoman(3999), "expected \"MMMCMXCIX\" from toRoman(3999)");
        assertEquals("CDXLIV", Roman.toRoman(444), "expected \"CDXLIV\" from toRoman(444)");
    }

    @Test
    void outOfRange() {
        assertThrows(IllegalArgumentException.class, () -> Roman.toRoman(0),
                "expected IllegalArgumentException from toRoman(0)");
        assertThrows(IllegalArgumentException.class, () -> Roman.toRoman(-5),
                "expected IllegalArgumentException from toRoman(-5)");
        assertThrows(IllegalArgumentException.class, () -> Roman.toRoman(4000),
                "expected IllegalArgumentException from toRoman(4000)");
    }

    @Test
    void readingBack() {
        assertEquals(1, Roman.fromRoman("I"), "expected 1 from fromRoman(\"I\")");
        assertEquals(8, Roman.fromRoman("VIII"), "expected 8 from fromRoman(\"VIII\")");
        assertEquals(49, Roman.fromRoman("XLIX"), "expected 49 from fromRoman(\"XLIX\")");
        assertEquals(1994, Roman.fromRoman("MCMXCIV"), "expected 1994 from fromRoman(\"MCMXCIV\")");
        assertEquals(3999, Roman.fromRoman("MMMCMXCIX"), "expected 3999 from fromRoman(\"MMMCMXCIX\")");
    }

    @Test
    void readingThePairs() {
        assertEquals(4, Roman.fromRoman("IV"), "expected 4 from fromRoman(\"IV\")");
        assertEquals(9, Roman.fromRoman("IX"), "expected 9 from fromRoman(\"IX\")");
        assertEquals(40, Roman.fromRoman("XL"), "expected 40 from fromRoman(\"XL\")");
        assertEquals(90, Roman.fromRoman("XC"), "expected 90 from fromRoman(\"XC\")");
        assertEquals(400, Roman.fromRoman("CD"), "expected 400 from fromRoman(\"CD\")");
        assertEquals(900, Roman.fromRoman("CM"), "expected 900 from fromRoman(\"CM\")");
    }

    @Test
    void everyNumberSurvivesTheRoundTrip() {
        for (int n = 1; n <= 3999; n++) {
            assertEquals(n, Roman.fromRoman(Roman.toRoman(n)), "expected " + n + " from fromRoman(toRoman(" + n + "))");
        }
    }

    @Test
    void neverFourOfTheSameSymbol() {
        for (int n = 1; n <= 3999; n++) {
            String r = Roman.toRoman(n);
            assertFalse(r.matches(".*(.)\\1{3}.*"),
                    "expected no symbol four times in a row, but " + n + " came out as " + r);
        }
    }
}
