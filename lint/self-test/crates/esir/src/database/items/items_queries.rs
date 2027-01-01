// Every line here breaks a rule on purpose (scripts/check_selftest.sh). Never compiled.
use crate::core::cart::Cart;
use rust_decimal::Decimal;

const FIND: &str = "SELECT * FROM items";

fn find(table: &str) -> String {
    format!("SELECT id FROM {table}")
}
