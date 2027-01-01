// Breaks a rule on purpose (scripts/check_selftest.sh). Never compiled.
use tokio::time::sleep;

fn now() {
    let time = std::time::SystemTime::now();
}
