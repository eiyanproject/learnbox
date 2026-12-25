import static org.junit.jupiter.api.Assertions.*;

import org.junit.jupiter.api.Test;

class AccountTest {

    @Test
    void twoArgumentConstructor() {
        Account a = new Account("ada", 50);
        assertEquals("ada", a.getOwner(),
                "getOwner should return the name given to the constructor");
        assertEquals(50.0, a.getBalance(), 0.0001,
                "getBalance should return the starting balance: store it in the constructor");
    }

    @Test
    void oneArgumentConstructorStartsAtZero() {
        assertEquals(0.0, new Account("bob").getBalance(), 0.0001,
                "the one-argument constructor should start at 0: call this(owner, 0)");
    }

    @Test
    void depositAddsToTheBalance() {
        Account a = new Account("ada");
        a.deposit(30);
        a.deposit(20);
        assertEquals(50.0, a.getBalance(), 0.0001,
                "after deposits of 30 and 20 the balance should be 50: add each amount");
    }

    @Test
    void depositRejectsZeroAndNegative() {
        Account a = new Account("ada");
        assertThrows(IllegalArgumentException.class, () -> a.deposit(0),
                "deposit(0) should throw IllegalArgumentException: reject amounts of zero or less");
        assertThrows(IllegalArgumentException.class, () -> a.deposit(-5),
                "deposit(-5) should throw IllegalArgumentException: reject amounts of zero or less");
    }

    @Test
    void withdrawSubtracts() {
        Account a = new Account("ada", 100);
        a.withdraw(40);
        assertEquals(60.0, a.getBalance(), 0.0001,
                "after withdrawing 40 from 100 the balance should be 60: subtract the amount");
    }

    @Test
    void withdrawRejectsMoreThanTheBalance() {
        Account a = new Account("ada", 10);
        assertThrows(IllegalArgumentException.class, () -> a.withdraw(11),
                "withdrawing more than the balance should throw IllegalArgumentException");
        assertEquals(10.0, a.getBalance(), 0.0001, "a rejected withdrawal should not change the balance: check before you subtract");
    }

    @Test
    void transferMovesMoneyBothWays() {
        Account a = new Account("ada", 100);
        Account b = new Account("bob");
        a.transferTo(b, 25);
        assertEquals(75.0, a.getBalance(), 0.0001,
                "the sender should have 75 after transferring 25: withdraw from this account");
        assertEquals(25.0, b.getBalance(), 0.0001,
                "the receiver should have 25: deposit into the other account");
    }

    @Test
    void aFailedTransferLeavesBothUnchanged() {
        Account a = new Account("ada", 10);
        Account b = new Account("bob", 5);
        assertThrows(IllegalArgumentException.class, () -> a.transferTo(b, 50),
                "transferring more than the balance should throw IllegalArgumentException");
        assertEquals(10.0, a.getBalance(), 0.0001,
                "after a failed transfer the sender should still have 10");
        assertEquals(5.0, b.getBalance(), 0.0001,
                "the receiver should still have 5: withdraw first, then deposit");
    }

    @Test
    void mutatingThroughAParameterIsVisibleToTheCaller() {
        // Pass by value of the reference: the object is shared.
        Account a = new Account("ada", 100);
        Account b = new Account("bob");
        a.transferTo(b, 10);
        assertEquals(10.0, b.getBalance(), 0.0001,
                "the other account should have 10: deposit into the object you receive");
    }
}
