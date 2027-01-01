// Every line here breaks a rule on purpose (scripts/check_selftest.sh). Never compiled.
use crate::channel::send;
use rusqlite::Connection;

fn broken(name: &str, price: Decimal) -> i32 {
    let rounded = price.round_dp(2);
    match name {
        "cashier.create" => 1,
        _ => 0,
    }
}
