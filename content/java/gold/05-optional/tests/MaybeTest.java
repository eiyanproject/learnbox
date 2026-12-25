import static org.junit.jupiter.api.Assertions.*;

import java.util.Map;
import java.util.NoSuchElementException;
import java.util.Optional;
import org.junit.jupiter.api.Test;

class MaybeTest {

    private static final Map<String, String> PEOPLE = Map.of("a", "ada", "g", "grace");

    @Test
    void findReturnsThePresentValue() {
        assertEquals(Optional.of("ada"), Maybe.find(PEOPLE, "a"),
                "expected Optional[ada]: wrap map.get(key) with Optional.ofNullable");
    }

    @Test
    void findOnAMissingKeyIsEmptyNotNull() {
        Optional<String> result = Maybe.find(PEOPLE, "zz");
        assertNotNull(result,
                "never return null from a method that returns Optional: use Optional.ofNullable");
        assertTrue(result.isEmpty(),
                "a missing key should give an empty Optional: use Optional.ofNullable");
    }

    @Test
    void nameLengthOfAPresentValue() {
        assertEquals(3, Maybe.nameLength(PEOPLE, "a"),
                "\"ada\" has length 3: map the value to String::length");
        assertEquals(5, Maybe.nameLength(PEOPLE, "g"),
                "\"grace\" has length 5: map the value to String::length");
    }

    @Test
    void nameLengthFallsBackWhenMissing() {
        assertEquals(-1, Maybe.nameLength(PEOPLE, "zz"),
                "a missing key should give -1: use orElse(-1)");
    }

    @Test
    void firstNonBlankPrefersTheFirst() {
        assertEquals(Optional.of("a"),
                Maybe.firstNonBlank(Optional.of("a"), Optional.of("b")),
                "a holds \"a\", so expected a: check a before b");
    }

    @Test
    void firstNonBlankSkipsAnEmptyOptional() {
        assertEquals(Optional.of("b"), Maybe.firstNonBlank(Optional.empty(), Optional.of("b")),
                "a is empty, so expected b: use a.or(...)");
    }

    @Test
    void firstNonBlankSkipsABlankString() {
        assertEquals(Optional.of("b"), Maybe.firstNonBlank(Optional.of("   "), Optional.of("b")),
                "a holds only spaces, so expected b: filter with !s.isBlank()");
    }

    @Test
    void firstNonBlankOfTwoEmpties() {
        assertTrue(Maybe.firstNonBlank(Optional.empty(), Optional.empty()).isEmpty(),
                "both are empty, so the result should be empty");
    }

    @Test
    void requireValueReturnsThePresentValue() {
        assertEquals("ada", Maybe.requireValue(Optional.of("ada")),
                "expected \"ada\": return value.orElseThrow()");
    }

    @Test
    void requireValueThrowsWhenEmpty() {
        assertThrows(NoSuchElementException.class, () -> Maybe.requireValue(Optional.empty()),
                "an empty Optional should throw NoSuchElementException: use orElseThrow()");
    }

    @Test
    void orDefault() {
        assertEquals("ada", Maybe.orDefault(Optional.of("ada"), "nobody"),
                "a present value should win: expected \"ada\"");
        assertEquals("nobody", Maybe.orDefault(Optional.empty(), "nobody"),
                "an empty Optional should give the fallback \"nobody\": use orElse");
    }
}
