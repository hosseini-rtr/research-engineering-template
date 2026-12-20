//! Integration smoke test for the generated crate.
//! Extend alongside features (see docs/testing-strategy.md).

#[test]
fn smoke_greet() {
    assert_eq!(rust_service::greet(), "Hello, world!");
}
