import static org.junit.jupiter.api.Assertions.*;

import java.util.List;
import java.util.Map;
import java.util.concurrent.Callable;
import org.junit.jupiter.api.Test;

class ConcurrentTest {

    @Test
    void safeCountIsAlwaysExact() {
        assertEquals(40000, Concurrent.safeCount(4, 10000),
                "4 threads times 10000 should be exactly 40000: use AtomicInteger and join every thread");
    }

    @Test
    void safeCountWithOneThread() {
        assertEquals(100, Concurrent.safeCount(1, 100),
                "expected 100: start the thread and join it before you read the total");
    }

    @Test
    void safeCountWithNoWork() {
        assertEquals(0, Concurrent.safeCount(4, 0),
                "no work should give 0: start the count at 0");
    }

    @Test
    void racyCountNeverExceedsTheTotal() {
        // It may lose updates, but it cannot invent them.
        int result = Concurrent.racyCount(4, 10000);
        assertTrue(result <= 40000,
                "increments can be lost, never gained: reset the field to 0 at the start");
        assertTrue(result > 0,
                "the result should be above 0: add to the field and join every thread");
    }

    @Test
    void racyCountIsSingleThreadCorrect() {
        // With one thread there is nothing to race against.
        assertEquals(1000, Concurrent.racyCount(1, 1000),
                "one thread should give exactly 1000: reset the field and join the thread");
    }

    @Test
    void runAllReturnsResultsInOrder() throws Exception {
        List<Callable<Integer>> tasks = List.of(() -> 1, () -> 2, () -> 3);
        assertEquals(List.of(1, 2, 3), Concurrent.runAll(tasks),
                "expected [1, 2, 3]: use invokeAll and read the futures in order");
    }

    @Test
    void runAllActuallyRunsEveryTask() throws Exception {
        List<Callable<Integer>> tasks = List.of(() -> 10, () -> 20);
        assertEquals(30, Concurrent.runAll(tasks).stream().mapToInt(Integer::intValue).sum(),
                "10 + 20 should be 30: call get() on every future");
    }

    @Test
    void runAllWithNoTasks() throws Exception {
        assertEquals(List.of(), Concurrent.runAll(List.of()),
                "no tasks should give an empty list");
    }

    @Test
    void concurrentTallyCounts() {
        Map<String, Integer> counts = Concurrent.concurrentTally(List.of("a", "b", "a"));
        assertEquals(2, counts.get("a"),
                "\"a\" appears 2 times: count with merge");
        assertEquals(1, counts.get("b"),
                "\"b\" appears once: count with merge");
    }

    @Test
    void concurrentTallySurvivesAParallelLoad() {
        List<String> many = new java.util.ArrayList<>();
        for (int i = 0; i < 20000; i++) {
            many.add(i % 2 == 0 ? "even" : "odd");
        }
        Map<String, Integer> counts = Concurrent.concurrentTally(many);
        assertEquals(10000, counts.get("even"),
                "expected 10000 for \"even\": use a ConcurrentHashMap with merge; a plain HashMap loses updates");
        assertEquals(10000, counts.get("odd"),
                "expected 10000 for \"odd\": use a ConcurrentHashMap with merge");
    }
}
