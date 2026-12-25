public class Greeter {

    // greet returns the text and does not print it, so a test can check it.
    public static String greet(String name) {
        return "Hello, " + name + "!";
    }

    // The launcher needs this exact signature. main does the printing.
    public static void main(String[] args) {
        System.out.println(greet("world"));
    }
}
