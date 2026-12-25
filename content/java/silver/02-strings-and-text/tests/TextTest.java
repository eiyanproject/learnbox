import static org.junit.jupiter.api.Assertions.*;

import org.junit.jupiter.api.Test;

class TextTest {

    @Test
    void shoutTrimsAndUppercases() {
        assertEquals("HELLO!", Text.shout("  hello "),
                "shout should remove the outer spaces, use capitals and add !");
    }

    @Test
    void shoutOnAlreadyCleanInput() {
        assertEquals("JAVA!", Text.shout("java"),
                "shout(\"java\") should be JAVA!: use capitals and add !");
    }

    @Test
    void reverseReversesTheCharacters() {
        assertEquals("avaj", Text.reverse("java"),
                "reverse(\"java\") should be avaj: use StringBuilder reverse()");
    }

    @Test
    void reverseOfEmptyIsEmpty() {
        assertEquals("", Text.reverse(""),
                "the reverse of an empty string should be an empty string");
    }

    @Test
    void reverseOfOneCharacter() {
        assertEquals("x", Text.reverse("x"),
                "the reverse of one character should be the same character");
    }

    @Test
    void sameContentForEqualLiterals() {
        assertTrue(Text.sameContent("java", "java"),
                "two equal strings should give true");
    }

    @Test
    void sameContentForStringsBuiltAtRuntime() {
        // Built so it is NOT the pooled literal: == would be false here.
        String built = new StringBuilder("ja").append("va").toString();
        assertTrue(Text.sameContent("java", built),
                "sameContent should be true for equal text: use equals, not ==");
    }

    @Test
    void differentContentIsNotEqual() {
        assertFalse(Text.sameContent("java", "rust"),
                "different text should give false");
    }

    @Test
    void initialsFromTwoNames() {
        assertEquals("A.L.", Text.initials("ada lovelace"),
                "initials should give A.L.: first letter of each name, in capitals, then a full stop");
    }

    @Test
    void initialsFromThreeNames() {
        assertEquals("A.L.K.", Text.initials("ada lovelace king"),
                "three names should give A.L.K.: handle every part, not only two");
    }

    @Test
    void initialsIgnoreExtraSpacing() {
        assertEquals("G.H.", Text.initials("  grace   hopper "),
                "extra spaces should make no difference (G.H.): trim, then split on runs of spaces");
    }
}
