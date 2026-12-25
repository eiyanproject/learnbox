import static org.junit.jupiter.api.Assertions.*;

import java.io.IOException;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.List;
import org.junit.jupiter.api.Test;
import org.junit.jupiter.api.io.TempDir;

class Files2Test {

    @TempDir
    Path tmp;

    @Test
    void saveThenLoad() {
        Path p = tmp.resolve("a.txt");
        Files2.save(p, "hello");
        assertEquals("hello", Files2.load(p, "missing"),
                "expected \"hello\": save must write the text and load must read it");
    }

    @Test
    void saveCreatesParentDirectories() {
        Path p = tmp.resolve("deep/nested/a.txt");
        Files2.save(p, "hi");
        assertTrue(Files.exists(p),
                "the parent directories should exist: call Files.createDirectories first");
    }

    @Test
    void saveTruncatesAnExistingFile() {
        Path p = tmp.resolve("a.txt");
        Files2.save(p, "a long piece of text");
        Files2.save(p, "short");
        assertEquals("short", Files2.load(p, ""),
                "expected \"short\": save must replace the old text, not add to it");
    }

    @Test
    void loadFallsBackWhenMissing() {
        assertEquals("missing", Files2.load(tmp.resolve("nope.txt"), "missing"),
                "a missing file should give the fallback: check Files.exists first");
    }

    @Test
    void countsLines() {
        Path p = tmp.resolve("lines.txt");
        Files2.save(p, "one\ntwo\nthree\n");
        assertEquals(3, Files2.countLines(p),
                "expected 3 lines: count the stream from Files.lines");
    }

    @Test
    void countsZeroLinesInAnEmptyFile() throws IOException {
        Path p = tmp.resolve("empty.txt");
        Files.writeString(p, "");
        assertEquals(0, Files2.countLines(p),
                "an empty file has 0 lines: count the stream from Files.lines");
    }

    @Test
    void countLinesReleasesTheFile() throws IOException {
        // If the stream were left open, deleting would fail on some platforms
        // and the handle would leak on all of them.
        Path p = tmp.resolve("lines.txt");
        Files2.save(p, "a\nb\n");
        Files2.countLines(p);
        assertTrue(Files.deleteIfExists(p),
                "the file should no longer be held open: close Files.lines with try-with-resources");
    }

    @Test
    void appendAddsToTheEnd() {
        Path p = tmp.resolve("log.txt");
        Files2.append(p, "first");
        Files2.append(p, "second");
        assertEquals(2, Files2.countLines(p),
                "two appends should give 2 lines: add \"\\n\" and use APPEND");
        assertTrue(Files2.load(p, "").startsWith("first"),
                "the first line should stay first: use StandardOpenOption.APPEND");
    }

    @Test
    void appendCreatesTheFileIfMissing() {
        Path p = tmp.resolve("new.txt");
        Files2.append(p, "line");
        assertTrue(Files.exists(p),
                "append should create the file: add StandardOpenOption.CREATE");
    }

    @Test
    void findContainingFiltersLines() {
        Path p = tmp.resolve("log.txt");
        Files2.save(p, "error one\nok\nerror two\n");
        assertEquals(List.of("error one", "error two"), Files2.findContaining(p, "error"),
                "expected both error lines in order: filter with contains(needle)");
    }

    @Test
    void findContainingCanMatchNothing() {
        Path p = tmp.resolve("log.txt");
        Files2.save(p, "ok\n");
        assertEquals(List.of(), Files2.findContaining(p, "error"),
                "no line matches, so expected an empty list");
    }
}
