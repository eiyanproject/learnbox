public class Text {

    // Each call returns a new String, so the calls are chained.
    public static String shout(String s) {
        return s.trim().toUpperCase() + "!";
    }

    // StringBuilder can change its content, and it has reverse().
    public static String reverse(String s) {
        return new StringBuilder(s).reverse().toString();
    }

    // equals compares the text. == would compare the objects.
    public static boolean sameContent(String a, String b) {
        return a.equals(b);
    }

    // trim first, then split on runs of whitespace (\\s+).
    public static String initials(String fullName) {
        StringBuilder out = new StringBuilder();
        for (String part : fullName.trim().split("\\s+")) {
            if (!part.isEmpty()) {
                out.append(Character.toUpperCase(part.charAt(0))).append('.');
            }
        }
        return out.toString();
    }

    public static void main(String[] args) {
        System.out.println(shout("  hello "));
        System.out.println(initials("ada lovelace"));
    }
}
