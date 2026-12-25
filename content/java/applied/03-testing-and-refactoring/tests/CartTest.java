import static org.junit.jupiter.api.Assertions.*;

import org.junit.jupiter.api.Test;

class CartTest {

    @Test
    void anEmptyCartHasNothingInIt() {
        Cart cart = new Cart();
        assertEquals(0, cart.itemCount(), "expected 0 items in an empty cart: check itemCount");
        assertEquals(0.0, cart.total(), 0.001, "expected a total of 0.0 for an empty cart: check total");
    }

    @Test
    void addingItemsCountsTheQuantity() {
        Cart cart = new Cart();
        cart.addItem("apple", 2, 1.50);
        cart.addItem("pear", 1, 2.00);
        assertEquals(3, cart.itemCount(), "expected 3, the total quantity and not the number of lines: check itemCount");
    }

    @Test
    void addingTheSameNameIncreasesTheQuantity() {
        Cart cart = new Cart();
        cart.addItem("apple", 2, 1.50);
        cart.addItem("apple", 3, 1.50);
        assertEquals(5, cart.itemCount(),
                "expected 5 after adding 2 and then 3 apples: check what addItem does with a name it already has");
    }

    @Test
    void subtotalMultipliesQuantityByPrice() {
        Cart cart = new Cart();
        cart.addItem("apple", 2, 1.50);
        cart.addItem("pear", 1, 2.00);
        assertEquals(5.00, cart.subtotal(), 0.001,
                "expected a subtotal of 5.00: check that subtotal multiplies quantity by unit price");
    }

    @Test
    void quantityMustBePositive() {
        Cart cart = new Cart();
        assertThrows(IllegalArgumentException.class, () -> cart.addItem("apple", 0, 1.0),
                "expected IllegalArgumentException for a quantity of 0: check the rule in addItem");
        assertThrows(IllegalArgumentException.class, () -> cart.addItem("apple", -1, 1.0),
                "expected IllegalArgumentException for a quantity of -1: check the rule in addItem");
    }

    @Test
    void totalWithoutACouponIsTheSubtotal() {
        Cart cart = new Cart();
        cart.addItem("apple", 2, 1.50);
        assertEquals(3.00, cart.total(), 0.001, "expected 3.00 with no coupon: check total");
    }

    @Test
    void save10TakesTenPercent() {
        Cart cart = new Cart();
        cart.addItem("apple", 2, 1.50);
        cart.applyCoupon("SAVE10");
        assertEquals(2.70, cart.total(), 0.001,
                "expected 2.70 with SAVE10: check the discount that applyCoupon sets");
    }

    @Test
    void halfTakesFiftyPercent() {
        Cart cart = new Cart();
        cart.addItem("apple", 2, 1.50);
        cart.applyCoupon("HALF");
        assertEquals(1.50, cart.total(), 0.001,
                "expected 1.50 with HALF: check the discount that applyCoupon sets");
    }

    @Test
    void anUnknownCouponIsRejected() {
        Cart cart = new Cart();
        assertThrows(IllegalArgumentException.class, () -> cart.applyCoupon("FREESTUFF"),
                "expected IllegalArgumentException for an unknown code: check applyCoupon");
    }

    @Test
    void theTotalIsRoundedToTwoDecimals() {
        Cart cart = new Cart();
        cart.addItem("thing", 3, 0.335);   // 1.005 before discount
        assertEquals(1.01, cart.total(), 0.0001, "expected 1.01: check how total rounds to 2 decimals");
    }

    @Test
    void addingAfterACouponStillDiscounts() {
        Cart cart = new Cart();
        cart.applyCoupon("HALF");
        cart.addItem("apple", 2, 1.00);
        assertEquals(1.00, cart.total(), 0.001,
                "expected 1.00: the coupon must also apply to items added after it");
    }
}
