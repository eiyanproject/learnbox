import static org.junit.jupiter.api.Assertions.*;

import java.util.List;
import org.junit.jupiter.api.Test;

class ToolTest {

    private static final List<String> LINES =
            List.of("the cat sat", "on the mat", "and slept");

    @Test
    void parsesACommand() {
        assertEquals("count", Tool.parse(new String[] {"count"}).command(),
                "expected the command count: check which word parse takes as the command");
    }

    @Test
    void parsesAFlagWithAValue() {
        Tool.Options o = Tool.parse(new String[] {"count", "--file", "a.txt"});
        assertEquals("a.txt", o.file(), "expected the file a.txt: check what parse does with --file");
    }

    @Test
    void parsesABooleanFlag() {
        assertTrue(Tool.parse(new String[] {"count", "--verbose"}).verbose(),
                "expected verbose to be true with --verbose: check that flag in parse");
        assertFalse(Tool.parse(new String[] {"count"}).verbose(),
                "expected verbose to be false without --verbose: check its starting value");
    }

    @Test
    void flagsCanComeInAnyOrder() {
        Tool.Options o = Tool.parse(new String[] {"--file", "a.txt", "find", "--pattern", "x"});
        assertEquals("find", o.command(), "expected the command find: the command may come after options");
        assertEquals("a.txt", o.file(),
                "expected the file a.txt: check how parse reads the word after --file");
        assertEquals("x", o.pattern(),
                "expected the pattern x: check how parse reads the word after --pattern");
    }

    @Test
    void anUnknownFlagIsRejectedByName() {
        IllegalArgumentException e = assertThrows(IllegalArgumentException.class,
                () -> Tool.parse(new String[] {"count", "--fil", "a.txt"}),
                "expected IllegalArgumentException for the unknown option --fil: check what parse does with it");
        assertTrue(e.getMessage().contains("--fil"), "expected the message to contain --fil: put the bad option in the message");
    }

    @Test
    void aMissingCommandIsRejected() {
        assertThrows(IllegalArgumentException.class, () -> Tool.parse(new String[] {"--verbose"}),
                "expected IllegalArgumentException when there is no command: check the end of parse");
    }

    @Test
    void aFlagWithoutItsValueIsRejected() {
        assertThrows(IllegalArgumentException.class,
                () -> Tool.parse(new String[] {"count", "--file"}),
                "expected IllegalArgumentException when --file has no value: check that a next word exists");
    }

    @Test
    void countCountsLines() {
        assertEquals("3", Tool.run(Tool.parse(new String[] {"count"}), LINES),
                "expected \"3\" lines: check count in run");
    }

    @Test
    void wordsCountsWords() {
        assertEquals("8", Tool.run(Tool.parse(new String[] {"words"}), LINES),
                "expected \"8\" words: check how words splits the lines");
    }

    @Test
    void findReturnsMatchingLines() {
        String out = Tool.run(Tool.parse(new String[] {"find", "--pattern", "the"}), LINES);
        assertTrue(out.contains("the cat sat"),
                "expected the output to contain 'the cat sat': check which lines find keeps");
        assertTrue(out.contains("on the mat"),
                "expected the output to contain 'on the mat': check which lines find keeps");
        assertFalse(out.contains("and slept"),
                "expected 'and slept' to be left out: it does not contain the pattern");
    }

    @Test
    void findWithoutAPatternIsRejected() {
        assertThrows(IllegalArgumentException.class,
                () -> Tool.run(Tool.parse(new String[] {"find"}), LINES),
                "expected IllegalArgumentException for find with no --pattern: check this case in run");
    }

    @Test
    void anUnknownCommandIsRejected() {
        assertThrows(IllegalArgumentException.class,
                () -> Tool.run(Tool.parse(new String[] {"frobnicate"}), LINES),
                "expected IllegalArgumentException for an unknown command: check this case in run");
    }

    @Test
    void runNeverTouchesTheDisk() {
        // The whole point of passing lines in: no file, no fixture, no I/O.
        assertEquals("0", Tool.run(Tool.parse(new String[] {"count"}), List.of()),
                "expected \"0\" for an empty list of lines: run must count only the lines it is given");
    }

    @Test
    void usageNamesTheCommands() {
        String usage = Tool.usage();
        assertTrue(usage.contains("count") && usage.contains("words") && usage.contains("find"),
                "expected the usage line to name count, words and find: check usage");
    }
}
