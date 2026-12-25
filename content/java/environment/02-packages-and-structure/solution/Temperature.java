public class Temperature {

    // static final makes a constant: one copy for the class, never reassigned.
    public static final double ABSOLUTE_ZERO = -273.15;

    // private: code outside the class must use the methods (encapsulation).
    private double celsius;

    public Temperature(double celsius) {
        this.celsius = celsius;
    }

    public double getCelsius() {
        return celsius;
    }

    public void setCelsius(double celsius) {
        this.celsius = celsius;
    }

    public double toFahrenheit() {
        // 9.0 and 5.0 are double, so no fraction is dropped.
        return celsius * 9.0 / 5.0 + 32;
    }

    public static void main(String[] args) {
        Temperature t = new Temperature(100);
        System.out.println(t.getCelsius() + "C is " + t.toFahrenheit() + "F");
    }
}
