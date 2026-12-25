import static org.junit.jupiter.api.Assertions.*;

import java.util.List;
import java.util.function.Supplier;
import org.junit.jupiter.api.Test;

class FuncsTest {

    @Test
    void transformWithALambda() {
        assertEquals("JAVA", Funcs.transform("java", s -> s.toUpperCase()),
                "expected \"JAVA\": return t.apply(s)");
    }

    @Test
    void transformWithAMethodReference() {
        assertEquals("JAVA", Funcs.transform("java", String::toUpperCase),
                "expected \"JAVA\" with a method reference: return t.apply(s)");
    }

    @Test
    void applyTwiceComposesTheFunction() {
        assertEquals(8, Funcs.applyTwice(n -> n * 2, 2),
                "doubling 2 twice should give 8: apply f to the result of f.apply(x)");
        assertEquals(4, Funcs.applyTwice(n -> n + 1, 2),
                "adding 1 to 2 twice should give 4: apply f two times");
    }

    @Test
    void describeAllMapsEveryItem() {
        assertEquals(List.of("A", "B"), Funcs.describeAll(List.of("a", "b"), String::toUpperCase),
                "expected [A, B]: add f.apply(item) for each item, in order");
    }

    @Test
    void describeAllLeavesTheInputAlone() {
        List<String> input = List.of("a");
        Funcs.describeAll(input, String::toUpperCase);
        assertEquals(List.of("a"), input,
                "the input list should stay [a]: build a new list");
    }

    @Test
    void describeAllOnAnEmptyList() {
        assertEquals(List.of(), Funcs.describeAll(List.of(), String::toUpperCase),
                "an empty list should give an empty list");
    }

    @Test
    void keepFiltersOnThePredicate() {
        assertEquals(List.of("aa", "bb"),
                Funcs.keep(List.of("aa", "c", "bb"), s -> s.length() == 2),
                "expected [aa, bb]: add only the items for which test.test(item) is true");
    }

    @Test
    void keepCanMatchNothing() {
        assertEquals(List.of(), Funcs.keep(List.of("a"), s -> s.isEmpty()),
                "nothing matches, so the list should be empty");
    }

    @Test
    void counterCountsUp() {
        Supplier<Integer> c = Funcs.counter();
        assertEquals(1, c.get(),
                "the first get() should return 1: add 1 before you return");
        assertEquals(2, c.get(),
                "the second get() should return 2: keep the count between calls");
        assertEquals(3, c.get(),
                "the third get() should return 3: keep the count between calls");
    }

    @Test
    void eachCounterIsIndependent() {
        Supplier<Integer> a = Funcs.counter();
        Supplier<Integer> b = Funcs.counter();
        a.get();
        a.get();
        assertEquals(1, b.get(),
                "a fresh counter should start at 1: create the state inside counter(), not in a static field");
    }

    @Test
    void transformerIsAFunctionalInterface() {
        assertNotNull(Funcs.Transformer.class.getAnnotation(FunctionalInterface.class),
                "Transformer has no @FunctionalInterface: add it above the interface");
    }
}
