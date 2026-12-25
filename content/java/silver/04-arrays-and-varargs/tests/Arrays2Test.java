import static org.junit.jupiter.api.Assertions.*;

import java.util.Arrays;
import org.junit.jupiter.api.Test;

class Arrays2Test {

    @Test
    void sumsSeveralValues() {
        assertEquals(6, Arrays2.sum(1, 2, 3),
                "sum(1, 2, 3) should be 6: add every value");
    }

    @Test
    void sumOfNoArgumentsIsZero() {
        assertEquals(0, Arrays2.sum(), "sum() should be 0: with no arguments, values is an empty array, not null");
    }

    @Test
    void sumAcceptsAnArrayDirectly() {
        assertEquals(10, Arrays2.sum(new int[] {1, 2, 3, 4}),
                "sum of the array 1,2,3,4 should be 10: add every element");
    }

    @Test
    void largestFindsTheMaximum() {
        assertEquals(9, Arrays2.largest(new int[] {3, 9, 4}),
                "largest of 3,9,4 should be 9");
    }

    @Test
    void largestWorksWithNegatives() {
        assertEquals(-2, Arrays2.largest(new int[] {-5, -2, -9}),
                "largest of -5,-2,-9 should be -2: start from the first element, not 0");
    }

    @Test
    void largestOfEmptyThrows() {
        assertThrows(IllegalArgumentException.class, () -> Arrays2.largest(new int[] {}),
                "an empty array should throw IllegalArgumentException: check values.length first");
    }

    @Test
    void copyWithoutRemovesEveryOccurrence() {
        assertArrayEquals(new int[] {1, 3}, Arrays2.copyWithout(new int[] {1, 2, 3, 2}, 2),
                "should remove every 2 and keep 1,3 in order");
    }

    @Test
    void copyWithoutShrinksTheArray() {
        assertEquals(2, Arrays2.copyWithout(new int[] {1, 2, 3, 2}, 2).length,
                "expected length 2: count the values to keep, then make an array of that size");
    }

    @Test
    void copyWithoutLeavesTheOriginalAlone() {
        int[] original = {1, 2, 3};
        Arrays2.copyWithout(original, 2);
        assertArrayEquals(new int[] {1, 2, 3}, original,
                "the original array should not change: write into a new array");
    }

    @Test
    void copyWithoutRemovingEverything() {
        assertEquals(0, Arrays2.copyWithout(new int[] {5, 5}, 5).length,
                "removing every value should give an array of length 0");
    }

    @Test
    void gridHasTheRightShape() {
        int[][] g = Arrays2.grid(2, 3);
        assertEquals(2, g.length, "grid(2, 3) should have 2 rows: use new int[rows][cols]");
        assertEquals(3, g[0].length, "each row should have 3 cells: use new int[rows][cols]");
    }

    @Test
    void gridContents() {
        assertTrue(Arrays.deepEquals(new int[][] {{0, 1, 2}, {3, 4, 5}}, Arrays2.grid(2, 3)),
                "grid(2, 3) should be {{0,1,2},{3,4,5}}: cell [r][c] holds r * cols + c");
    }

    @Test
    void gridRowsAreIndependentObjects() {
        int[][] g = Arrays2.grid(2, 2);
        g[0][0] = 99;
        assertEquals(2, g[1][0], "changing one row should not change another: each row needs its own array");
    }
}
