import static org.junit.jupiter.api.Assertions.*;

import java.util.List;
import java.util.Map;
import java.util.Optional;
import org.junit.jupiter.api.Test;

class PipeTest {

    @Test
    void longNamesFiltersThenMaps() {
        assertEquals(List.of("GRACE", "ALAN"), Pipe.longNames(List.of("ada", "grace", "alan"), 3),
                "expected [GRACE, ALAN]: filter by length, then map to upper case");
    }

    @Test
    void longNamesUsesStrictlyGreaterThan() {
        assertEquals(List.of(), Pipe.longNames(List.of("abc"), 3),
                "\"abc\" is not longer than 3: use > and not >=");
    }

    @Test
    void longNamesOnAnEmptyList() {
        assertEquals(List.of(), Pipe.longNames(List.of(), 1),
                "an empty list should give an empty list");
    }

    @Test
    void totalSumsTheLengths() {
        assertEquals(12, Pipe.total(List.of("ada", "grace", "alan")),
                "expected 12: mapToInt(String::length), then sum()");
    }

    @Test
    void totalOfEmptyIsZero() {
        assertEquals(0, Pipe.total(List.of()),
                "an empty list should give 0");
    }

    @Test
    void groupByLength() {
        Map<Integer, List<String>> grouped = Pipe.groupByLength(List.of("ada", "bob", "grace"));
        assertEquals(List.of("ada", "bob"), grouped.get(3),
                "length 3 should hold [ada, bob]: use Collectors.groupingBy(String::length)");
        assertEquals(List.of("grace"), grouped.get(5),
                "length 5 should hold [grace]: group each item under its length");
    }

    @Test
    void groupByLengthHasNoEmptyBuckets() {
        assertFalse(Pipe.groupByLength(List.of("ada")).containsKey(4),
                "there is no item of length 4, so there should be no key 4");
    }

    @Test
    void firstMatchingFindsIt() {
        assertEquals(Optional.of("grace"),
                Pipe.firstMatching(List.of("ada", "grace", "gwen"), s -> s.startsWith("g")),
                "expected Optional[grace]: filter(test), then findFirst()");
    }

    @Test
    void firstMatchingReturnsEmptyRatherThanNull() {
        Optional<String> result = Pipe.firstMatching(List.of("ada"), s -> s.startsWith("z"));
        assertNotNull(result,
                "return the Optional itself, never null");
        assertTrue(result.isEmpty(),
                "nothing matches, so expected an empty Optional: return what findFirst() gives");
    }

    @Test
    void joinedWithCommas() {
        assertEquals("a,b,c", Pipe.joined(List.of("a", "b", "c")),
                "expected \"a,b,c\": join with a comma and no space");
    }

    @Test
    void joinedOfOneAndOfNone() {
        assertEquals("a", Pipe.joined(List.of("a")),
                "one item should give \"a\", with no comma");
        assertEquals("", Pipe.joined(List.of()),
                "no items should give \"\"");
    }
}
