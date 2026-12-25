import static org.junit.jupiter.api.Assertions.*;

import java.lang.annotation.RetentionPolicy;
import org.junit.jupiter.api.Test;

class MetaTest {

    @Test
    void theAnnotationIsRetainedAtRuntime() {
        java.lang.annotation.Retention r =
                Meta.Marked.class.getAnnotation(java.lang.annotation.Retention.class);
        assertNotNull(r,
                "Marked has no @Retention: add @Retention(RetentionPolicy.RUNTIME)");
        assertEquals(RetentionPolicy.RUNTIME, r.value(),
                "expected RUNTIME: the default is CLASS, which reflection cannot see");
    }

    @Test
    void theAnnotationTargetsMethods() {
        assertNotNull(Meta.Marked.class.getAnnotation(java.lang.annotation.Target.class),
                "Marked has no @Target: add @Target(ElementType.METHOD)");
    }

    @Test
    void findsTheAnnotatedMethods() {
        assertEquals(java.util.List.of("one", "two"), Meta.methodsWith(Meta.Sample.class),
                "expected [one, two]: keep the declared methods that have @Marked, and sort the names");
    }

    @Test
    void doesNotIncludeUnannotatedMethods() {
        assertFalse(Meta.methodsWith(Meta.Sample.class).contains("three"),
                "three() has no @Marked, so leave it out: check isAnnotationPresent");
    }

    @Test
    void resultIsSortedSoItIsDeterministic() {
        java.util.List<String> names = Meta.methodsWith(Meta.Sample.class);
        java.util.List<String> sorted = new java.util.ArrayList<>(names);
        java.util.Collections.sort(sorted);
        assertEquals(sorted, names,
                "the names should be sorted: call Collections.sort, because reflection has no set order");
    }

    @Test
    void readsTheAnnotationValue() {
        assertEquals("first", Meta.describeAnnotation(Meta.Sample.class, "one"),
                "expected \"first\": return the value() of the annotation");
    }

    @Test
    void reportsNoneForTheDefaultValue() {
        assertEquals("none", Meta.describeAnnotation(Meta.Sample.class, "two"),
                "an empty value should give \"none\": check value.isEmpty()");
    }

    @Test
    void reportsNoneForAnUnannotatedMethod() {
        assertEquals("none", Meta.describeAnnotation(Meta.Sample.class, "three"),
                "a method without @Marked should give \"none\"");
    }

    @Test
    void reportsNoneForAMethodThatDoesNotExist() {
        assertEquals("none", Meta.describeAnnotation(Meta.Sample.class, "nope"),
                "an unknown method name should give \"none\", not an exception");
    }

    @Test
    void anEmptyClassHasNoAnnotatedMethods() {
        assertEquals(java.util.List.of(), Meta.methodsWith(String.class),
                "String has no @Marked methods, so expected an empty list");
    }
}
