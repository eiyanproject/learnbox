import static org.junit.jupiter.api.Assertions.*;

import java.lang.annotation.RetentionPolicy;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.ArrayList;
import java.util.List;
import org.junit.jupiter.api.Test;
import org.junit.jupiter.api.io.TempDir;

class GoldPaper3Test {

    @TempDir
    Path tmp;

    @Test
    void parallelSumOfASmallList() {
        assertEquals(6, GoldPaper3.parallelSum(List.of(1, 2, 3)),
                "expected a total of 6: check what parallelSum adds");
    }

    @Test
    void parallelSumIsExactUnderLoad() {
        List<Integer> many = new ArrayList<>();
        for (int i = 0; i < 100000; i++) {
            many.add(1);
        }
        assertEquals(100000, GoldPaper3.parallelSum(many),
                "expected exactly 100000: check that the threads of parallelSum do not share a total that changes");
    }

    @Test
    void parallelSumOfEmpty() {
        assertEquals(0, GoldPaper3.parallelSum(List.of()),
                "expected 0 for an empty list: check what the total starts from");
    }

    @Test
    void countsWordsInAFile() throws Exception {
        Path p = tmp.resolve("a.txt");
        Files.writeString(p, "one two\nthree\n");
        assertEquals(3, GoldPaper3.wordCount(p), "expected 3 words: check how wordCount splits the lines");
    }

    @Test
    void ignoresBlankLinesAndExtraSpacing() throws Exception {
        Path p = tmp.resolve("b.txt");
        Files.writeString(p, "  one   two  \n\n\nthree\n");
        assertEquals(3, GoldPaper3.wordCount(p),
                "expected 3 words: check what wordCount does with blank lines and extra spaces");
    }

    @Test
    void wordCountReleasesTheFile() throws Exception {
        Path p = tmp.resolve("c.txt");
        Files.writeString(p, "a b\n");
        GoldPaper3.wordCount(p);
        assertTrue(Files.deleteIfExists(p), "expected the file to be deleted: wordCount must close the stream from Files.lines");
    }

    @Test
    void theAnnotationSurvivesToRuntime() {
        java.lang.annotation.Retention r =
                GoldPaper3.Checked.class.getAnnotation(java.lang.annotation.Retention.class);
        assertNotNull(r, "expected a retention policy on @Checked: check the annotations on its declaration");
        assertEquals(RetentionPolicy.RUNTIME, r.value(),
                "expected RUNTIME retention: check the value of @Retention on @Checked");
    }

    @Test
    void findsAnnotatedMethodsInOrder() {
        assertEquals(List.of("alpha", "beta"), GoldPaper3.annotatedNames(GoldPaper3.Sample.class),
                "expected [alpha, beta]: check which methods carry @Checked, and sort the names");
    }

    @Test
    void skipsUnannotatedMethods() {
        assertFalse(GoldPaper3.annotatedNames(GoldPaper3.Sample.class).contains("gamma"),
                "expected gamma to be left out: it must not carry @Checked, and check what annotatedNames keeps");
    }

    @Test
    void safelyReturnsTheResult() {
        assertEquals(42, GoldPaper3.safely(() -> 42, -1),
                "expected 42, the result of the task: check what safely returns when nothing fails");
    }

    @Test
    void safelyFallsBackOnAnyException() {
        assertEquals(-1, GoldPaper3.safely(() -> {
            throw new IllegalStateException("boom");
        }, -1), "expected -1, the fallback: check what safely does with an unchecked exception");
        assertEquals(-1, GoldPaper3.safely(() -> {
            throw new java.io.IOException("checked too");
        }, -1), "expected -1, the fallback: check what safely does with a checked exception");
    }
}
