import static org.junit.jupiter.api.Assertions.*;

import org.junit.jupiter.api.Test;

class BookingTest {

    @Test
    void newBookingsStartPending() {
        assertEquals(Status.PENDING, Reservation.of("AB123", 2).status(),
                "expected PENDING for a new booking: check the status that of sets");
    }

    @Test
    void accessorsComeFromTheRecord() {
        Reservation r = Reservation.of("AB123", 2);
        assertEquals("AB123", r.reference(),
                "expected reference() to give AB123: check the components of Reservation");
        assertEquals(2, r.guests(), "expected guests() to give 2: check the components of Reservation");
    }

    @Test
    void confirmProducesANewConfirmedBooking() {
        Reservation pending = Reservation.of("AB123", 2);
        Reservation confirmed = pending.confirm();
        assertEquals(Status.CONFIRMED, confirmed.status(),
                "expected CONFIRMED: check the status of what confirm returns");
        assertEquals(Status.PENDING, pending.status(), "expected the old booking to stay PENDING: confirm must return a new record");
    }

    @Test
    void cancelProducesACancelledBooking() {
        assertEquals(Status.CANCELLED, Reservation.of("AB123", 2).cancel().status(),
                "expected CANCELLED: check the status of what cancel returns");
    }

    @Test
    void confirmKeepsTheOtherFields() {
        Reservation c = Reservation.of("AB123", 4).confirm();
        assertEquals("AB123", c.reference(),
                "expected the reference AB123 after confirm: check what confirm copies");
        assertEquals(4, c.guests(), "expected 4 guests after confirm: check what confirm copies");
    }

    @Test
    void onlyCancelledIsFinal() {
        assertTrue(Status.CANCELLED.isFinal(), "expected true for CANCELLED: check isFinal");
        assertFalse(Status.PENDING.isFinal(), "expected false for PENDING: check isFinal");
        assertFalse(Status.CONFIRMED.isFinal(), "expected false for CONFIRMED: check isFinal");
    }

    @Test
    void guestsMustBeAtLeastOne() {
        assertThrows(IllegalArgumentException.class, () -> Reservation.of("AB123", 0),
                "expected IllegalArgumentException for 0 guests: check the rule for guests in the compact constructor");
        assertThrows(IllegalArgumentException.class, () -> Reservation.of("AB123", -1),
                "expected IllegalArgumentException for -1 guests: check the rule for guests in the compact constructor");
    }

    @Test
    void referenceMustNotBeBlankOrNull() {
        assertThrows(IllegalArgumentException.class, () -> Reservation.of("", 1),
                "expected IllegalArgumentException for an empty reference: check the rule for the reference");
        assertThrows(IllegalArgumentException.class, () -> Reservation.of("   ", 1),
                "expected IllegalArgumentException for a reference of only spaces: check the rule for a blank reference");
        assertThrows(IllegalArgumentException.class, () -> Reservation.of(null, 1),
                "expected IllegalArgumentException for a null reference: check for null before you use the reference");
    }

    @Test
    void validationRunsForEveryConstructionPath() {
        // The compact constructor guards the canonical constructor too.
        assertThrows(IllegalArgumentException.class,
                () -> new Reservation("AB1", 0, Status.CONFIRMED),
                "expected IllegalArgumentException from new Reservation: put the checks in the compact constructor");
    }

    @Test
    void equalBookingsAreEqual() {
        assertEquals(Reservation.of("AB123", 2), Reservation.of("AB123", 2),
                "expected two bookings with the same values to be equal: check that Reservation is a record");
    }
}
