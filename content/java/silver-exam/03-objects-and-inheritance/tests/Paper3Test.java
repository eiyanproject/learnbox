import static org.junit.jupiter.api.Assertions.*;

import org.junit.jupiter.api.Test;

class Paper3Test {

    @Test
    void baseAnimalSpeaks() {
        assertEquals("...", new Animal("x").speak(), "expected ... from Animal: check its speak()");
    }

    @Test
    void noArgumentConstructorChains() {
        assertEquals("unnamed", new Animal().getName(),
                "expected the name unnamed: the no-argument constructor should call this(\"unnamed\")");
    }

    @Test
    void subclassesOverrideSpeak() {
        assertEquals("woof", new Dog("rex").speak(), "expected woof from Dog: check its speak()");
        assertEquals("meow", new Cat("tom").speak(), "expected meow from Cat: check its speak()");
    }

    @Test
    void subclassConstructorPassesTheNameUp() {
        assertEquals("rex", new Dog("rex").getName(), "expected rex: check what the Dog constructor does with its name");
    }

    @Test
    void describeUsesTheOverriddenMethod() {
        // describe() is defined on Animal and calls speak(); the Dog's version
        // runs because dispatch follows the object, not the declaring class.
        assertEquals("rex says woof", new Dog("rex").describe(),
                "expected rex says woof: check how describe() gets the name and the sound");
    }

    @Test
    void aParentVariableRunsTheChildImplementation() {
        Animal a = new Dog("rex");
        assertEquals("woof", a.speak(), "expected woof from a Dog held in an Animal variable: check Dog's speak()");
    }

    @Test
    void soundOfAcceptsAnySubclass() {
        assertEquals("woof", Paper3.soundOf(new Dog("rex")), "expected woof: soundOf should use the sound of the Dog");
        assertEquals("meow", Paper3.soundOf(new Cat("tom")), "expected meow: soundOf should use the sound of the Cat");
        assertEquals("...", Paper3.soundOf(new Animal("generic")),
                "expected ...: soundOf should use the sound of the Animal");
    }

    @Test
    void subclassesAreAnimals() {
        assertTrue(new Dog("rex") instanceof Animal, "Dog should be an Animal: check its class line");
        assertTrue(new Cat("tom") instanceof Animal, "Cat should be an Animal: check its class line");
    }

    @Test
    void polymorphicArray() {
        Animal[] zoo = {new Dog("a"), new Cat("b"), new Animal("c")};
        assertEquals("woof", zoo[0].speak(), "expected woof from the Dog in the array: check its speak()");
        assertEquals("meow", zoo[1].speak(), "expected meow from the Cat in the array: check its speak()");
        assertEquals("...", zoo[2].speak(), "expected ... from the Animal in the array: check its speak()");
    }
}
