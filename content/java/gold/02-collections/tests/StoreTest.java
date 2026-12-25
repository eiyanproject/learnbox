import static org.junit.jupiter.api.Assertions.*;

import java.util.List;
import java.util.Map;
import org.junit.jupiter.api.Test;

class StoreTest {

    @Test
    void countsWords() {
        assertEquals(Map.of("the", 2, "cat", 1, "dog", 1), Store.countWords("the cat the dog"),
                "expected the=2, cat=1, dog=1: split into words and count each with merge");
    }

    @Test
    void countingIsCaseInsensitive() {
        assertEquals(Map.of("the", 3), Store.countWords("The the THE"),
                "expected the=3: lowercase the text before counting");
    }

    @Test
    void countingIgnoresExtraWhitespace() {
        assertEquals(Map.of("a", 1, "b", 1), Store.countWords("  a   b "),
                "expected a=1, b=1: split on \\\\s+ and skip empty strings");
    }

    @Test
    void countingAnEmptyString() {
        assertTrue(Store.countWords("").isEmpty(),
                "an empty string should give an empty map: skip the empty word");
    }

    @Test
    void firstUniqueKeepsInsertionOrder() {
        // "the" repeats, so the first word appearing once is "cat".
        assertEquals("cat", Store.firstUnique("the cat the dog"),
                "expected \"cat\": keep insertion order (LinkedHashMap) and take the first count of 1");
    }

    @Test
    void firstUniqueWhenEverythingRepeats() {
        assertNull(Store.firstUnique("a a b b"),
                "every word repeats, so the result should be null");
    }

    @Test
    void sortedByValueOrdersDescending() {
        List<Map.Entry<String, Integer>> sorted =
                Store.sortedByValue(Map.of("a", 1, "b", 5, "c", 3));
        assertEquals("b", sorted.get(0).getKey(),
                "b has the highest count (5), so it should be first: reverse the value order");
        assertEquals("c", sorted.get(1).getKey(),
                "c (3) should be second: sort by count from high to low");
        assertEquals("a", sorted.get(2).getKey(),
                "a (1) should be last: sort by count from high to low");
    }

    @Test
    void tiesBreakOnTheKey() {
        List<Map.Entry<String, Integer>> sorted =
                Store.sortedByValue(Map.of("zebra", 2, "apple", 2));
        assertEquals("apple", sorted.get(0).getKey(),
                "equal counts should sort by key ascending, so apple comes first: use thenComparing");
    }

    @Test
    void dedupeKeepsFirstSeenOrder() {
        assertEquals(List.of("b", "a", "c"), Store.dedupe(List.of("b", "a", "b", "c", "a")),
                "expected [b, a, c]: keep first-seen order, for example with a LinkedHashSet");
    }

    @Test
    void dedupeOfAnEmptyList() {
        assertEquals(List.of(), Store.dedupe(List.of()),
                "an empty list should give an empty list");
    }
}
