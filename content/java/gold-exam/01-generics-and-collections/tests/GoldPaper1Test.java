import static org.junit.jupiter.api.Assertions.*;

import java.util.ArrayList;
import java.util.HashSet;
import java.util.List;
import java.util.Map;
import java.util.Set;
import org.junit.jupiter.api.Test;

class GoldPaper1Test {

    @Test
    void copyMovesEveryElement() {
        List<Object> dst = new ArrayList<>();
        GoldPaper1.copy(List.of(1, 2, 3), dst);
        assertEquals(List.of(1, 2, 3), dst,
                "expected dst to hold [1, 2, 3]: check which elements copy adds, and in what order");
    }

    @Test
    void copyAcceptsAWiderDestination() {
        // ? super Integer means an Object list is a legal destination.
        List<Object> dst = new ArrayList<>();
        GoldPaper1.<Integer>copy(List.of(1), dst);
        assertEquals(1, dst.get(0), "expected 1 at the start of the Object list: check that copy adds to dst");
    }

    @Test
    void copyAppendsRatherThanReplaces() {
        List<Object> dst = new ArrayList<>(List.of("x"));
        GoldPaper1.copy(List.of("y"), dst);
        assertEquals(List.of("x", "y"), dst,
                "expected [x, y]: copy should keep what dst already held and add at the end");
    }

    @Test
    void pairHoldsBothValues() {
        GoldPaper1.Pair<String, Integer> p = new GoldPaper1.Pair<>("a", 1);
        assertEquals("a", p.getFirst(), "expected getFirst() to give a: check the constructor and getFirst");
        assertEquals(1, p.getSecond(), "expected getSecond() to give 1: check the constructor and getSecond");
    }

    @Test
    void equalPairsAreEqual() {
        assertEquals(new GoldPaper1.Pair<>("a", 1), new GoldPaper1.Pair<>("a", 1),
                "expected two pairs with equal parts to be equal: check equals");
    }

    @Test
    void differentPairsAreNotEqual() {
        assertNotEquals(new GoldPaper1.Pair<>("a", 1), new GoldPaper1.Pair<>("a", 2),
                "expected pairs with different second values to be unequal: check what equals compares");
        assertNotEquals(new GoldPaper1.Pair<>("a", 1), "not a pair",
                "expected a pair to be unequal to a String: check what equals does with other types");
    }

    @Test
    void equalPairsShareAHashCode() {
        assertEquals(new GoldPaper1.Pair<>("a", 1).hashCode(),
                new GoldPaper1.Pair<>("a", 1).hashCode(),
                "expected equal pairs to have equal hash codes: check hashCode");
    }

    @Test
    void pairsWorkAsSetMembers() {
        // This is what the contract is actually for.
        Set<GoldPaper1.Pair<String, Integer>> set = new HashSet<>();
        set.add(new GoldPaper1.Pair<>("a", 1));
        assertTrue(set.contains(new GoldPaper1.Pair<>("a", 1)),
                "expected the set to find an equal pair: check that equals and hashCode agree");
        set.add(new GoldPaper1.Pair<>("a", 1));
        assertEquals(1, set.size(), "expected a set size of 1 after adding an equal pair again: check equals and hashCode");
    }

    @Test
    void frequencyCounts() {
        assertEquals(Map.of("a", 2, "b", 1), GoldPaper1.frequency(List.of("a", "b", "a")),
                "expected {a=2, b=1}: check how frequency counts each item");
    }

    @Test
    void frequencyOfEmptyIsEmpty() {
        assertTrue(GoldPaper1.frequency(List.of()).isEmpty(),
                "expected an empty map for an empty list: check what frequency starts with");
    }

    @Test
    void intersectionKeepsCommonItems() {
        assertEquals(List.of(2, 3), GoldPaper1.intersection(List.of(1, 2, 3), List.of(3, 2, 9)),
                "expected [2, 3]: check which items intersection keeps, and in what order");
    }

    @Test
    void intersectionRemovesDuplicates() {
        assertEquals(List.of(1), GoldPaper1.intersection(List.of(1, 1), List.of(1)),
                "expected [1] with no repeats: check how intersection handles duplicates");
    }

    @Test
    void disjointListsIntersectToNothing() {
        assertEquals(List.of(), GoldPaper1.intersection(List.of(1), List.of(2)),
                "expected an empty list when nothing is shared: check which items intersection keeps");
    }
}
