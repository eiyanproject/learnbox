import static org.junit.jupiter.api.Assertions.*;

import java.util.ArrayList;
import java.util.List;
import org.junit.jupiter.api.Test;

class BoxesTest {

    @Test
    void boxHoldsAndReturnsAValue() {
        Boxes.Box<String> b = new Boxes.Box<>("hello");
        assertEquals("hello", b.get(),
                "get() should return \"hello\": store the constructor value in a field");
    }

    @Test
    void boxCanBeReassigned() {
        Boxes.Box<Integer> b = new Boxes.Box<>(1);
        b.set(2);
        assertEquals(2, b.get(),
                "get() should return 2 after set(2): set must replace the stored value");
    }

    @Test
    void boxWorksForAnyType() {
        assertEquals(List.of(1, 2), new Boxes.Box<>(List.of(1, 2)).get(),
                "get() should return the list [1, 2]: use T for the field and for get()");
    }

    @Test
    void sumAllAcceptsIntegers() {
        assertEquals(6.0, Boxes.sumAll(List.of(1, 2, 3)), 0.0001,
                "1, 2 and 3 should add to 6.0: add each n.doubleValue()");
    }

    @Test
    void sumAllAcceptsDoubles() {
        // The same method takes List<Double> because of ? extends Number.
        assertEquals(4.0, Boxes.sumAll(List.of(1.5, 2.5)), 0.0001,
                "1.5 and 2.5 should add to 4.0: add each n.doubleValue()");
    }

    @Test
    void sumAllOfEmptyIsZero() {
        assertEquals(0.0, Boxes.sumAll(List.of()), 0.0001,
                "an empty list should give 0.0: start the total at 0");
    }

    @Test
    void addNumbersIntoAnIntegerList() {
        List<Integer> target = new ArrayList<>();
        Boxes.addNumbers(target, 3);
        assertEquals(List.of(1, 2, 3), target,
                "expected [1, 2, 3]: add the numbers 1 to count in order");
    }

    @Test
    void addNumbersIntoAWiderList() {
        // ? super Integer means an Object list is acceptable too.
        List<Object> target = new ArrayList<>();
        Boxes.addNumbers(target, 2);
        assertEquals(List.of(1, 2), target,
                "a List<Object> should receive [1, 2]: add 1 to count to target");
    }

    @Test
    void firstOrDefaultReturnsTheFirst() {
        assertEquals("a", Boxes.firstOrDefault(List.of("a", "b"), "z"),
                "expected the first element \"a\": return list.get(0)");
    }

    @Test
    void firstOrDefaultFallsBack() {
        assertEquals("z", Boxes.firstOrDefault(List.<String>of(), "z"),
                "an empty list should give the fallback \"z\": check isEmpty() first");
    }

    @Test
    void largestOfComparables() {
        assertEquals(9, Boxes.largest(List.of(3, 9, 4)),
                "the largest of 3, 9, 4 is 9: keep the item for which compareTo is greater than 0");
        assertEquals("pear", Boxes.largest(List.of("apple", "pear", "fig")),
                "the largest of apple, pear, fig is \"pear\": use compareTo, not the length");
    }

    @Test
    void largestOfEmptyThrows() {
        assertThrows(IllegalArgumentException.class, () -> Boxes.largest(List.<Integer>of()),
                "an empty list should throw IllegalArgumentException: check isEmpty() first");
    }
}
