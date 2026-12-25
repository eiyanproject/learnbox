import static org.junit.jupiter.api.Assertions.*;

import java.util.List;
import java.util.Map;
import org.junit.jupiter.api.Test;

class GoldPaper2Test {

    @Test
    void averageOfSeveral() {
        assertEquals(4.0, GoldPaper2.averageLength(List.of("ada", "grace")), 0.0001,
                "expected an average length of 4.0: check what averageLength takes the average of");
    }

    @Test
    void averageOfEmptyIsZeroNotAnException() {
        assertEquals(0.0, GoldPaper2.averageLength(List.of()), 0.0001,
                "expected 0.0 for an empty list, with no exception: check how averageLength reads the OptionalDouble");
    }

    @Test
    void groupsByFirstLetter() {
        Map<Character, List<String>> grouped =
                GoldPaper2.namesByInitial(List.of("ada", "alan", "grace"));
        assertEquals(List.of("ada", "alan"), grouped.get('a'),
                "expected [ada, alan] under 'a': check the key and the order in each group");
        assertEquals(List.of("grace"), grouped.get('g'),
                "expected [grace] under 'g': check the key that namesByInitial groups by");
    }

    @Test
    void groupingAnEmptyListGivesAnEmptyMap() {
        assertTrue(GoldPaper2.namesByInitial(List.of()).isEmpty(),
                "expected an empty map for an empty list: check namesByInitial");
    }

    @Test
    void countsLongerThan() {
        assertEquals(2, GoldPaper2.countLongerThan(List.of("ada", "grace", "alan"), 3),
                "expected 2 strings longer than 3: check the condition in countLongerThan");
    }

    @Test
    void countIsStrictlyGreaterThan() {
        assertEquals(0, GoldPaper2.countLongerThan(List.of("abc"), 3),
                "expected 0, because a length of 3 is not longer than 3: check the comparison");
    }

    @Test
    void summariseShowsEndsAndSize() {
        assertEquals("a..c (3)", GoldPaper2.summarise(List.of("a", "b", "c")),
                "expected a..c (3): check the first item, the last item and the count");
    }

    @Test
    void summariseOfOneItem() {
        assertEquals("a..a (1)", GoldPaper2.summarise(List.of("a")),
                "expected a..a (1): check what summarise does when the first item is also the last");
    }

    @Test
    void summariseOfEmpty() {
        assertEquals("none", GoldPaper2.summarise(List.of()),
                "expected none for an empty list: check that case before you read any item");
    }

    @Test
    void topNOrdersByLengthDescending() {
        assertEquals(List.of("grace", "alan"),
                GoldPaper2.topN(List.of("ada", "grace", "alan"), 2),
                "expected [grace, alan]: check that topN puts the longest first");
    }

    @Test
    void topNBreaksTiesAlphabetically() {
        assertEquals(List.of("ada", "bob"), GoldPaper2.topN(List.of("bob", "ada"), 2),
                "expected [ada, bob]: check how topN orders items of equal length");
    }

    @Test
    void topNWhenNIsLargerThanTheList() {
        assertEquals(2, GoldPaper2.topN(List.of("a", "b"), 10).size(),
                "expected all 2 items when n is larger than the list: check how topN applies n");
    }
}
