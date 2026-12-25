import static org.junit.jupiter.api.Assertions.*;

import java.lang.reflect.Modifier;
import org.junit.jupiter.api.Test;

class ShapesTest {

    @Test
    void circleArea() {
        assertEquals(Math.PI * 4, new Circle(2).area(), 0.0001,
                "a circle of radius 2 should have area Math.PI * 4: use Math.PI * r * r");
    }

    @Test
    void squareArea() {
        assertEquals(9.0, new Square(3).area(), 0.0001,
                "a square of side 3 should have area 9: use side * side");
    }

    @Test
    void shapeIsAbstract() {
        assertTrue(Modifier.isAbstract(Shape.class.getModifiers()),
                "Shape should be abstract, but it is not: add abstract before class");
    }

    @Test
    void namesComeFromTheSubclasses() {
        assertEquals("circle", new Circle(1).name(),
                "Circle.name() should return circle");
        assertEquals("square", new Square(1).name(),
                "Square.name() should return square");
    }

    @Test
    void theDefaultMethodIsInherited() {
        assertEquals("<circle>", new Circle(1).label(),
                "label() should give <circle>: write it as a default method in Named");
        assertEquals("<square>", new Square(1).label(),
                "label() should give <square>: build it from name()");
    }

    @Test
    void describeDispatchesToTheSubclass() {
        // describe() lives on Shape and calls area(), which is overridden:
        // the object's runtime type decides which one runs.
        Shape s = new Square(3);
        assertEquals("square area=9.0", s.describe(),
                "describe() should give \"square area=9.0\": use name() and area()");
    }

    @Test
    void aShapeVariableCanHoldEitherSubclass() {
        Shape[] shapes = {new Circle(1), new Square(2)};
        assertEquals(Math.PI, shapes[0].area(), 0.0001,
                "the Circle in the array should have area Math.PI");
        assertEquals(4.0, shapes[1].area(), 0.0001,
                "the Square in the array should have area 4.0");
    }

    @Test
    void shapesAreAlsoNamed() {
        assertTrue(new Circle(1) instanceof Named, "a Circle should be a Named, but it is not: add implements Named");
    }

    @Test
    void patternMatchingInstanceofNarrowsTheType() {
        Shape s = new Circle(2);
        if (s instanceof Circle c) {
            assertEquals(Math.PI * 4, c.area(), 0.0001,
                    "the matched Circle should have area Math.PI * 4");
        } else {
            fail("s should be a Circle: make Circle extend Shape");
        }
    }
}
