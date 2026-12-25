import static org.junit.jupiter.api.Assertions.*;

import org.junit.jupiter.api.Test;

class Paper2Test {

    @Test
    void chainedAppliesEveryStep() {
        assertEquals("HELLO_WORLD", Paper2.chained("  hello world "),
                "expected HELLO_WORLD: apply all three changes, in the order the task gives");
    }

    @Test
    void chainedOnAlreadyCleanInput() {
        assertEquals("JAVA", Paper2.chained("java"), "expected JAVA: the result should be in capitals");
    }

    @Test
    void identicalIsTrueForThePooledLiteral() {
        assertTrue(Paper2.identical("java", "java"), "expected true: equal literals are one shared object");
    }

    @Test
    void identicalIsFalseForARuntimeString() {
        String built = new StringBuilder("ja").append("va").toString();
        assertFalse(Paper2.identical("java", built), "expected false: identical should use ==, and these are two different objects");
    }

    @Test
    void equivalentIsTrueForBoth() {
        String built = new StringBuilder("ja").append("va").toString();
        assertTrue(Paper2.equivalent("java", "java"), "expected true: both strings hold the characters java");
        assertTrue(Paper2.equivalent("java", built), "expected true: equivalent should use equals, which compares the content");
    }

    @Test
    void sameElementsComparesContents() {
        assertTrue(Paper2.sameElements(new int[] {1, 2}, new int[] {1, 2}),
                "expected true: two different arrays with the same contents, for which equals() would say false");
    }

    @Test
    void sameElementsIsFalseWhenTheyDiffer() {
        assertFalse(Paper2.sameElements(new int[] {1, 2}, new int[] {2, 1}),
                "expected false for {1, 2} and {2, 1}: compare the elements in order");
        assertFalse(Paper2.sameElements(new int[] {1}, new int[] {1, 2}),
                "expected false for {1} and {1, 2}: check arrays of different lengths");
    }

    @Test
    void describeShowsContentsNotAHash() {
        String out = Paper2.describe(new int[] {1, 2, 3});
        assertEquals("[1, 2, 3] len=3", out, "expected the contents, then len= and the number of elements");
        assertFalse(out.contains("[I@"), "expected no [I@ text: use Arrays.toString, not the array itself");
    }

    @Test
    void describeAnEmptyArray() {
        assertEquals("[] len=0", Paper2.describe(new int[] {}), "expected [] len=0: check an empty array");
    }

    @Test
    void middleThird() {
        assertEquals("mid", Paper2.middle("premidpost".substring(0, 9)),
                "expected mid from premidpos: check where the middle third starts and ends");
        assertEquals("b", Paper2.middle("abc"), "expected b from abc: one third is one character here");
    }

    @Test
    void middleUsesAnExclusiveEnd() {
        assertEquals("34", Paper2.middle("123456"), "expected 34: substring(2, 4) is two characters, not three");
    }
}
