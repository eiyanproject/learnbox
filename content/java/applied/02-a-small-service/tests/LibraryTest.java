import static org.junit.jupiter.api.Assertions.*;

import java.util.List;
import java.util.Map;
import java.util.Optional;
import org.junit.jupiter.api.Test;

class LibraryTest {

    private static LibraryService service() {
        return new LibraryService(new InMemoryStore());
    }

    private static final Book DUNE = new Book("Dune", "Herbert", 1965);
    private static final Book MESSIAH = new Book("Dune Messiah", "Herbert", 1969);
    private static final Book NEUROMANCER = new Book("Neuromancer", "Gibson", 1984);

    @Test
    void addAndCount() {
        LibraryService s = service();
        s.add(DUNE);
        assertEquals(1, s.count(), "expected a count of 1 after one add: check add and count");
    }

    @Test
    void findReturnsTheBook() {
        LibraryService s = service();
        s.add(DUNE);
        assertEquals(Optional.of(DUNE), s.find("Dune"),
                "expected the stored book inside an Optional: check find and findByTitle");
    }

    @Test
    void findOnAMissingTitleIsEmpty() {
        assertTrue(service().find("Nothing").isEmpty(),
                "expected an empty Optional for a missing title: check find");
    }

    @Test
    void duplicateTitlesAreRejected() {
        LibraryService s = service();
        s.add(DUNE);
        assertThrows(IllegalStateException.class, () -> s.add(DUNE),
                "expected IllegalStateException for a title that is already stored: check add");
        assertEquals(1, s.count(), "expected the count to stay 1: a rejected add must not store anything");
    }

    @Test
    void groupsTitlesByAuthor() {
        LibraryService s = service();
        s.add(DUNE);
        s.add(MESSIAH);
        s.add(NEUROMANCER);
        Map<String, List<String>> byAuthor = s.titlesByAuthor();
        assertEquals(List.of("Dune", "Dune Messiah"), byAuthor.get("Herbert"),
                "expected Herbert to have [Dune, Dune Messiah]: check the grouping and the order in titlesByAuthor");
        assertEquals(List.of("Neuromancer"), byAuthor.get("Gibson"),
                "expected Gibson to have [Neuromancer]: check the grouping in titlesByAuthor");
    }

    @Test
    void theStoreKeepsInsertionOrder() {
        BookStore store = new InMemoryStore();
        store.save(NEUROMANCER);
        store.save(DUNE);
        assertEquals(List.of(NEUROMANCER, DUNE), store.all(),
                "expected the books in the order they were saved: check what InMemoryStore uses to hold them");
    }

    @Test
    void theServiceWorksWithAnyStoreImplementation() {
        // The point of the interface: a different implementation, no change
        // to the service.
        BookStore counting = new BookStore() {
            private final BookStore inner = new InMemoryStore();
            int saves;

            @Override
            public void save(Book book) {
                saves++;
                inner.save(book);
            }

            @Override
            public Optional<Book> findByTitle(String title) {
                return inner.findByTitle(title);
            }

            @Override
            public List<Book> all() {
                return inner.all();
            }
        };
        LibraryService s = new LibraryService(counting);
        s.add(DUNE);
        assertEquals(1, s.count(),
                "expected a count of 1 with another store: the service must use only the BookStore it was given");
    }

    @Test
    void aBlankTitleIsRejectedByTheModel() {
        assertThrows(IllegalArgumentException.class, () -> new Book("", "x", 2000),
                "expected IllegalArgumentException for a blank title: check the compact constructor of Book");
    }

    @Test
    void anEmptyServiceGroupsToAnEmptyMap() {
        assertTrue(service().titlesByAuthor().isEmpty(),
                "expected an empty map when there are no books: check titlesByAuthor");
    }
}
