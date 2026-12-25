import static org.junit.jupiter.api.Assertions.*;

import java.lang.reflect.Method;
import java.lang.reflect.Modifier;
import org.junit.jupiter.api.Test;

class GreeterTest {

    @Test
    void greetsByName() {
        assertEquals("Hello, world!", Greeter.greet("world"),
                "greet(\"world\") should return exactly Hello, world! (check the comma, space and !)");
    }

    @Test
    void greetsSomeoneElse() {
        assertEquals("Hello, Ada!", Greeter.greet("Ada"),
                "greet should use the name it receives: return Hello, <name>!");
    }

    @Test
    void handlesAnEmptyName() {
        assertEquals("Hello, !", Greeter.greet(""),
                "with an empty name, greet should still return Hello, ! and nothing else");
    }

    @Test
    void greetIsStaticAndReturnsAString() throws Exception {
        Method m = Greeter.class.getMethod("greet", String.class);
        assertTrue(Modifier.isStatic(m.getModifiers()), "greet should be static, but it is not: add static before the return type");
        assertEquals(String.class, m.getReturnType(), "greet should return a String: change the return type and use return, not print");
    }

    @Test
    void mainHasTheRequiredSignature() throws Exception {
        Method m = Greeter.class.getMethod("main", String[].class);
        assertTrue(Modifier.isPublic(m.getModifiers()), "main should be public, but it is not: add public");
        assertTrue(Modifier.isStatic(m.getModifiers()), "main should be static, but it is not: add static");
        assertEquals(void.class, m.getReturnType(), "main should return nothing: declare it void");
    }
}
