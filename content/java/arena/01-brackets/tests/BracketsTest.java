import static org.junit.jupiter.api.Assertions.*;

import org.junit.jupiter.api.Test;

class BracketsTest {

    @Test
    void balancedCode() {
        assertTrue(Brackets.balanced("(a[0] + {b})"), "expected true from balanced(\"(a[0] + {b})\")");
        assertTrue(Brackets.balanced("()[]{}"), "expected true from balanced(\"()[]{}\")");
        assertTrue(Brackets.balanced("{[()()]}"), "expected true from balanced(\"{[()()]}\")");
    }

    @Test
    void nothingToBalance() {
        assertTrue(Brackets.balanced(""), "expected true from balanced(\"\")");
        assertTrue(Brackets.balanced("no brackets here"), "expected true from balanced(\"no brackets here\")");
    }

    @Test
    void wrongKind() {
        assertFalse(Brackets.balanced("(]"), "expected false from balanced(\"(]\")");
        assertFalse(Brackets.balanced("{)"), "expected false from balanced(\"{)\")");
    }

    @Test
    void wrongOrder() {
        assertFalse(Brackets.balanced("([)]"), "expected false from balanced(\"([)]\")");
    }

    @Test
    void neverClosed() {
        assertFalse(Brackets.balanced("(("), "expected false from balanced(\"((\")");
        assertFalse(Brackets.balanced("f(a[i]"), "expected false from balanced(\"f(a[i]\")");
    }

    @Test
    void closedBeforeOpened() {
        assertFalse(Brackets.balanced(")("), "expected false from balanced(\")(\")");
        assertFalse(Brackets.balanced("]"), "expected false from balanced(\"]\")");
        assertFalse(Brackets.balanced("a) + (b"), "expected false from balanced(\"a) + (b\")");
    }

    @Test
    void depthOfFlatText() {
        assertEquals(0, Brackets.depth(""), "expected 0 from depth(\"\")");
        assertEquals(0, Brackets.depth("abc"), "expected 0 from depth(\"abc\")");
    }

    @Test
    void depthCountsNestingNotPairs() {
        assertEquals(1, Brackets.depth("()[]"), "expected 1 from depth(\"()[]\")");
        assertEquals(2, Brackets.depth("f(a[i], {x})"), "expected 2 from depth(\"f(a[i], {x})\")");
        assertEquals(4, Brackets.depth("{[(())]}()"), "expected 4 from depth(\"{[(())]}()\")");
    }

    @Test
    void depthOfUnbalancedIsMinusOne() {
        assertEquals(-1, Brackets.depth("(]"), "expected -1 from depth(\"(]\")");
        assertEquals(-1, Brackets.depth("(("), "expected -1 from depth(\"((\")");
        assertEquals(-1, Brackets.depth(")("), "expected -1 from depth(\")(\")");
        assertEquals(-1, Brackets.depth("((()))]"), "expected -1 from depth(\"((()))]\")");
    }

    @Test
    void aLongLine() {
        String open = "(".repeat(5000);
        String close = ")".repeat(5000);
        assertTrue(Brackets.balanced(open + close), "expected true for 5000 nested pairs");
        assertEquals(5000, Brackets.depth(open + close), "expected a depth of 5000 for 5000 nested pairs");
        assertFalse(Brackets.balanced(open + close + ")"),
                "expected false for 5000 nested pairs with one extra )");
    }
}
