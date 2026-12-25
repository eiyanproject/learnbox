import static org.junit.jupiter.api.Assertions.*;

import java.util.List;
import java.util.Map;
import java.util.NoSuchElementException;
import java.util.Optional;

import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.Test;

class LibraryTest {

    private Library lib;

    @BeforeEach
    void shelve() {
        lib = new Library();
        lib.addBook("111", "Dune");
        lib.addBook("222", "Emma");
        lib.addBook("333", "Ulysses");
        lib.addBook("444", "Beloved");
        lib.addBook("555", "Carrie");
    }

    @Test
    void everythingStartsOnTheShelf() {
        assertEquals(List.of("Beloved", "Carrie", "Dune", "Emma", "Ulysses"), lib.available(),
                "expected all five titles in alphabetical order before any loan");
        assertEquals(Optional.empty(), lib.whoHas("111"), "expected no holder for 111 before any loan");
        assertTrue(lib.loanCounts().isEmpty(), "expected no loan counts before any loan");
    }

    @Test
    void anEmptyLibrary() {
        Library empty = new Library();
        assertTrue(empty.available().isEmpty(), "expected no available titles in an empty library");
        assertTrue(empty.borrowedBy("ana").isEmpty(), "expected no books for ana in an empty library");
        assertTrue(empty.loanCounts().isEmpty(), "expected no loan counts in an empty library");
    }

    @Test
    void aDuplicateIsbnIsRefused() {
        assertThrows(IllegalArgumentException.class, () -> lib.addBook("111", "Dune, again"),
                "expected IllegalArgumentException for an ISBN that is already there");
        assertEquals(5, lib.available().size(), "expected 5 available books after the refused add");
        assertTrue(lib.available().contains("Dune"), "expected Dune to stay after the refused add");
    }

    @Test
    void twoCopiesOfATitleAreTwoBooks() {
        lib.addBook("999", "Dune");
        lib.lend("111", "ana");
        assertTrue(lib.available().contains("Dune"), "expected the second copy of Dune to be available");
        assertEquals(5, lib.available().size(), "expected 5 available books when one of 6 is on loan");
    }

    @Test
    void lending() {
        lib.lend("111", "ana");
        assertEquals(Optional.of("ana"), lib.whoHas("111"), "expected ana to have 111");
        assertEquals(List.of("Beloved", "Carrie", "Emma", "Ulysses"), lib.available(),
                "expected the four titles that are not on loan");
        assertEquals(List.of("Dune"), lib.borrowedBy("ana"), "expected ana to have [Dune]");
    }

    @Test
    void borrowedTitlesAreSorted() {
        lib.lend("333", "ana");
        lib.lend("111", "ana");
        lib.lend("222", "bo");
        assertEquals(List.of("Dune", "Ulysses"), lib.borrowedBy("ana"),
                "expected ana's titles in alphabetical order: [Dune, Ulysses]");
        assertEquals(List.of("Emma"), lib.borrowedBy("bo"), "expected bo to have [Emma]");
        assertTrue(lib.borrowedBy("nobody").isEmpty(), "expected an empty list for an unknown member");
    }

    @Test
    void anUnknownBookCannotBeLent() {
        assertThrows(NoSuchElementException.class, () -> lib.lend("000", "ana"),
                "expected NoSuchElementException for an unknown ISBN");
        assertTrue(lib.loanCounts().isEmpty(), "expected no loans after the refused call");
    }

    @Test
    void aBookOnLoanCannotBeLentAgain() {
        lib.lend("111", "ana");
        assertThrows(IllegalStateException.class, () -> lib.lend("111", "bo"),
                "expected IllegalStateException when bo asks for a book on loan");
        assertThrows(IllegalStateException.class, () -> lib.lend("111", "ana"),
                "expected IllegalStateException when ana asks again for the same book");
        assertEquals(Optional.of("ana"), lib.whoHas("111"), "expected ana to still have 111");
    }

    @Test
    void threeBooksIsTheLimit() {
        assertEquals(3, Library.LIMIT, "expected LIMIT to be 3");
        lib.lend("111", "ana");
        lib.lend("222", "ana");
        lib.lend("333", "ana");
        assertThrows(IllegalStateException.class, () -> lib.lend("444", "ana"),
                "expected IllegalStateException for a fourth book");
        assertEquals(Optional.empty(), lib.whoHas("444"),
                "expected 444 to stay on the shelf after the refused call");
        lib.lend("444", "bo");
        assertEquals(Optional.of("bo"), lib.whoHas("444"), "expected bo to have 444");
    }

    @Test
    void returningABookMakesRoom() {
        lib.lend("111", "ana");
        lib.lend("222", "ana");
        lib.lend("333", "ana");
        lib.giveBack("222");
        lib.lend("444", "ana");
        assertEquals(List.of("Beloved", "Dune", "Ulysses"), lib.borrowedBy("ana"),
                "expected [Beloved, Dune, Ulysses] after one return and one new loan");
        assertEquals(List.of("Carrie", "Emma"), lib.available(), "expected [Carrie, Emma] to be available");
    }

    @Test
    void anUnknownBookIsCheckedBeforeTheLimit() {
        lib.lend("111", "ana");
        lib.lend("222", "ana");
        lib.lend("333", "ana");
        assertThrows(NoSuchElementException.class, () -> lib.lend("000", "ana"),
                "expected NoSuchElementException, not the limit error, for an unknown ISBN");
    }

    @Test
    void givingBack() {
        lib.lend("111", "ana");
        lib.giveBack("111");
        assertEquals(Optional.empty(), lib.whoHas("111"), "expected no holder after the return");
        assertTrue(lib.borrowedBy("ana").isEmpty(), "expected ana to have no books after the return");
        lib.lend("111", "bo");
        assertEquals(Optional.of("bo"), lib.whoHas("111"), "expected bo to have the returned book");
    }

    @Test
    void givingBackWhatWasNotLent() {
        assertThrows(IllegalStateException.class, () -> lib.giveBack("111"),
                "expected IllegalStateException for a book that is not on loan");
        assertThrows(NoSuchElementException.class, () -> lib.giveBack("000"),
                "expected NoSuchElementException for an unknown ISBN");
    }

    @Test
    void whoHasAnUnknownBook() {
        assertThrows(NoSuchElementException.class, () -> lib.whoHas("000"),
                "expected NoSuchElementException from whoHas for an unknown ISBN");
    }

    @Test
    void loanCounts() {
        lib.lend("111", "ana");
        lib.lend("222", "ana");
        lib.lend("333", "bo");
        assertEquals(Map.of("ana", 2, "bo", 1), lib.loanCounts(), "expected {ana=2, bo=1}");
        lib.giveBack("333");
        assertEquals(Map.of("ana", 2), lib.loanCounts(), "expected only {ana=2} after bo returns the book");
    }

    @Test
    void whatComesBackIsACopy() {
        lib.lend("111", "ana");
        // An unmodifiable copy is as good as a modifiable one.
        try {
            lib.available().clear();
            lib.borrowedBy("ana").clear();
            lib.loanCounts().clear();
        } catch (UnsupportedOperationException ignored) {
        }
        assertEquals(4, lib.available().size(),
                "expected 4 available books after the returned list was cleared");
        assertEquals(List.of("Dune"), lib.borrowedBy("ana"),
                "expected ana to still have [Dune] after the returned list was cleared");
        assertEquals(Map.of("ana", 1), lib.loanCounts(),
                "expected {ana=1} after the returned map was cleared");
    }

    @Test
    void twoLibrariesDoNotShare() {
        Library other = new Library();
        other.addBook("111", "Dune");
        other.lend("111", "cy");
        assertEquals(Optional.empty(), lib.whoHas("111"),
                "expected no holder in the first library for a loan in the other one");
        assertEquals(Optional.of("cy"), other.whoHas("111"), "expected cy to have 111 in the other library");
    }
}
