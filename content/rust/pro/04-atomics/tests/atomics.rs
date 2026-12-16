use std::collections::HashSet;
use std::sync::Arc;
use std::thread;

use atomics_lesson::*;

#[test]
fn counter_under_contention() {
    let c = Arc::new(Counter::new());
    thread::scope(|s| {
        for _ in 0..8 {
            let c = Arc::clone(&c);
            s.spawn(move || {
                for _ in 0..50_000 {
                    c.increment();
                }
            });
        }
    });
    assert_eq!(c.get(), 400_000, "c.get() should return 400_000");
    c.add(100);
    assert_eq!(c.reset(), 400_100, "c.reset() should return 400_100: reset returns the value it had");
    assert_eq!(c.get(), 0, "c.get() should return 0");
}

#[test]
fn flag_publishes_data() {
    let flag = Arc::new(Flag::new());
    let data = Arc::new(SpinLock::new(Vec::new()));
    assert!(!flag.is_set(), "expected flag.is_set() to be false: a new Flag is not set");

    let (f, d) = (Arc::clone(&flag), Arc::clone(&data));
    let writer = thread::spawn(move || {
        d.lock().push(42);
        f.set();
    });
    writer.join().unwrap();

    assert!(flag.is_set(), "expected flag.is_set() to be true");
    assert_eq!(*data.lock(), [42], "*data.lock() should return [42]: the flag must publish the data written before it");
}

#[test]
fn ids_are_unique_and_bounded() {
    let ids = Arc::new(IdGenerator::new(0, 10_000));
    let mut all = Vec::new();
    thread::scope(|s| {
        let handles: Vec<_> = (0..8).map(|_| s.spawn(|| std::iter::from_fn(|| ids.next_id()).collect::<Vec<_>>())).collect();
        for h in handles {
            all.extend(h.join().unwrap());
        }
    });
    assert_eq!(all.len(), 10_000, "all.len() should return 10_000: every id from start to max - 1, once");
    assert_eq!(all.iter().copied().collect::<HashSet<_>>().len(), 10_000, "all.iter().copied().collect::<HashSet<_>>().len() should return 10_000: no id may be handed out twice");
    assert_eq!(ids.next_id(), None, "ids.next_id() should return None: None once max is reached");
}

#[test]
fn id_generator_range() {
    let ids = IdGenerator::new(100, 103);
    assert_eq!((ids.next_id(), ids.next_id(), ids.next_id(), ids.next_id()), (Some(100), Some(101), Some(102), None), "(ids.next_id(), ids.next_id(), ids.next_id(), ids.next_id()) should return (Some(100), Some(101), Some(102), None): start, start + 1, ..., then None");
    assert_eq!(IdGenerator::new(5, 5).next_id(), None, "IdGenerator::new(5, 5).next_id() should return None: start == max gives no ids");
}

#[test]
fn spin_lock_guards_the_value() {
    let lock = Arc::new(SpinLock::new(0u64));
    thread::scope(|s| {
        for _ in 0..4 {
            let lock = Arc::clone(&lock);
            s.spawn(move || {
                for _ in 0..20_000 {
                    let mut guard = lock.lock();
                    *guard += 1;
                }
            });
        }
    });
    assert_eq!(*lock.lock(), 80_000, "*lock.lock() should return 80_000: the lock must let one thread in at a time");
}

#[test]
fn orderings_are_deliberate() {
    let src = std::fs::read_to_string(concat!(env!("CARGO_MANIFEST_DIR"), "/src/lib.rs")).unwrap();
    assert!(src.contains("Ordering::Release"), "Flag::set should publish with Release");
    assert!(src.contains("Ordering::Acquire"), "Flag::is_set should observe with Acquire");
    assert!(src.contains("compare_exchange"), "IdGenerator needs a compare-and-swap loop");
}
