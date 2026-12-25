import static org.junit.jupiter.api.Assertions.*;

import java.util.ArrayList;
import java.util.List;
import java.util.Map;

import org.junit.jupiter.api.Test;

class WordIndexTest {

    private static final List<String> LINES = List.of("The cat sat.", "The Cat? The mat!");

    @Test
    void theExample() {
        Map<String, List<Integer>> index = WordIndex.build(LINES);
        assertEquals(Map.of("cat", List.of(1, 2), "mat", List.of(2), "sat", List.of(1), "the", List.of(1, 2)), index,
                "expected {cat=[1, 2], mat=[2], sat=[1], the=[1, 2]} from the two lines");
    }

    @Test
    void keysComeOutInAlphabeticalOrder() {
        assertEquals(List.of("cat", "mat", "sat", "the"), new ArrayList<>(WordIndex.build(LINES).keySet()),
                "expected the words in alphabetical order: cat, mat, sat, the");
        assertEquals(List.of("apple", "mango", "zebra"),
                new ArrayList<>(WordIndex.build(List.of("zebra mango", "apple")).keySet()),
                "expected the words in alphabetical order: apple, mango, zebra");
    }

    @Test
    void aWordTwiceOnOneLineIsListedOnce() {
        assertEquals(List.of(1), WordIndex.build(List.of("no no no")).get("no"),
                "expected [1] for a word three times on line 1");
        assertEquals(List.of(1, 3), WordIndex.build(List.of("go go", "stop", "go")).get("go"),
                "expected [1, 3] for 'go'");
    }

    @Test
    void onlyLettersMakeWords() {
        Map<String, List<Integer>> index = WordIndex.build(List.of("don't stop-go 42 times, R2D2!"));
        assertEquals(List.of("d", "don", "go", "r", "stop", "t", "times"), new ArrayList<>(index.keySet()),
                "expected the words d, don, go, r, stop, t, times");
    }

    @Test
    void wordsAreLowerCased() {
        Map<String, List<Integer>> index = WordIndex.build(List.of("Java JAVA java"));
        assertEquals(Map.of("java", List.of(1)), index, "expected only {java=[1]} from Java JAVA java");
    }

    @Test
    void blankLinesStillCount() {
        Map<String, List<Integer>> index = WordIndex.build(List.of("one", "", "   ", "two"));
        assertEquals(List.of(1), index.get("one"), "expected 'one' on line 1");
        assertEquals(List.of(4), index.get("two"),
                "expected 'two' on line 4, because blank lines are counted");
    }

    @Test
    void nothingIn() {
        assertTrue(WordIndex.build(List.of()).isEmpty(), "expected an empty map for no lines");
        assertTrue(WordIndex.build(List.of("...", "123")).isEmpty(),
                "expected an empty map for lines with no letters");
        assertTrue(WordIndex.top(List.of(), 3).isEmpty(), "expected an empty list from top for no lines");
    }

    @Test
    void topCountsEveryAppearance() {
        assertEquals(List.of("the", "cat"), WordIndex.top(LINES, 2), "expected [the, cat] as the top 2");
        assertEquals(List.of("the"), WordIndex.top(LINES, 1), "expected [the] as the top 1");
    }

    @Test
    void levelWordsGoAlphabetically() {
        assertEquals(List.of("the", "cat", "mat", "sat"), WordIndex.top(LINES, 4),
                "expected [the, cat, mat, sat]: words with equal counts in alphabetical order");
        assertEquals(List.of("a", "b", "c"), WordIndex.top(List.of("c b a"), 3),
                "expected [a, b, c] for three words with equal counts");
    }

    @Test
    void askingForMoreThanThereAre() {
        assertEquals(List.of("the", "cat", "mat", "sat"), WordIndex.top(LINES, 99),
                "expected all 4 words when n is 99");
    }

    @Test
    void askingForNone() {
        assertTrue(WordIndex.top(LINES, 0).isEmpty(), "expected an empty list when n is 0");
        assertTrue(WordIndex.top(LINES, -1).isEmpty(), "expected an empty list when n is -1");
    }

    @Test
    void aBiggerText() {
        List<String> lines = new ArrayList<>();
        for (int i = 0; i < 300; i++) {
            lines.add("alpha beta" + (i % 2 == 0 ? " gamma" : "") + (i % 3 == 0 ? " beta" : ""));
        }
        assertEquals(List.of("beta", "alpha", "gamma"), WordIndex.top(lines, 3),
                "expected [beta, alpha, gamma] as the top 3");
        Map<String, List<Integer>> index = WordIndex.build(lines);
        assertEquals(300, index.get("alpha").size(), "expected 'alpha' on 300 lines");
        assertEquals(150, index.get("gamma").size(), "expected 'gamma' on 150 lines");
        assertEquals(List.of(1, 3, 5), index.get("gamma").subList(0, 3),
                "expected 'gamma' to start with lines 1, 3, 5");
    }
}
