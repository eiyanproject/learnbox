use std::time::{Duration, Instant};

use futures_by_hand::*;

#[test]
fn ready_future() {
    assert_eq!(block_on(ready(42)), 42, "block_on(ready(42)) should return 42: Ready returns its value at the first poll");
    assert_eq!(block_on(ready(String::from("done"))), "done", "block_on(ready(String::from(\"done\"))) should return \"done\"");
}

#[test]
fn delay_future_waits() {
    let start = Instant::now();
    block_on(delay(Duration::from_millis(150)));
    let elapsed = start.elapsed();
    assert!(elapsed >= Duration::from_millis(140), "returned too early: {elapsed:?}");
    assert!(elapsed < Duration::from_secs(3), "took far too long: {elapsed:?}");
}

#[test]
fn pending_futures_are_polled_again() {
    assert_eq!(block_on(counter(5)), 6, "block_on(counter(5)) should return 6: n Pendings plus the final poll");
    assert_eq!(block_on(counter(0)), 1, "block_on(counter(0)) should return 1: zero Pendings: one poll");
}

#[test]
fn runs_async_blocks_and_await() {
    let output = block_on(async {
        let a = ready(2).await;
        delay(Duration::from_millis(20)).await;
        let b = counter(3).await;
        format!("{a}-{b}")
    });
    assert_eq!(output, "2-4", "output should be \"2-4\": await each future in order");
}

#[test]
fn nested_async_functions() {
    async fn add(a: u32, b: u32) -> u32 {
        delay(Duration::from_millis(5)).await;
        a + b
    }

    async fn total() -> u32 {
        add(1, 2).await + add(3, 4).await
    }

    assert_eq!(block_on(total()), 10, "block_on(total()) should return 10: nested async fns run on block_on too");
}

#[test]
fn block_on_does_not_busy_loop() {
    // A spin loop would burn CPU for the whole delay; parking uses almost none.
    let start = Instant::now();
    block_on(delay(Duration::from_millis(200)));
    assert!(start.elapsed() < Duration::from_secs(3), "expected start.elapsed() < Duration::from_secs(3) to be true: a 200 ms delay should finish promptly");
    let src = std::fs::read_to_string(concat!(env!("CARGO_MANIFEST_DIR"), "/src/lib.rs")).unwrap();
    assert!(src.contains("park"), "park the thread between polls instead of spinning");
}
