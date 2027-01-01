# Local database: backup, restore, damage, downgrade, unsent data

- Questions: is there a backup and restore of the local database; what if it is damaged, or the program goes back a version; how is unsent data kept and shown?
- Checked: 2027-01-01T17:48Z

## How they do it
### Teron (manual `maloprodaja`, https://doc.teron.rs/maloprodaja.html ; API https://api.teron.rs/)
- Encrypted backup of all device data to a file or to Teron's server; restores to the same or another device, Android and PC alike — teron/maloprodaja.txt:1411-1413
- Restore from file or server completely deletes the current data first — :1415-1417
- The server keeps only the last three backups per device; a support report is sent as a backup and may push out the oldest — :814
- Linux: stop the app, copy its data folder; restore into a cleared folder — teron/api.teron.rs.txt:4627-4629
- Uninstalling deletes all data; make a backup first — api.teron.rs.txt:4533
- Info screen shows receipts waiting for PURS, unconfirmed amount, and items waiting for portal sync — maloprodaja.txt:805
- Home icon has a red badge with the count of receipts waiting for PURS — :168
- Device failure or power cut between signing and saving: newer card applets let the LPFR fetch and save the last signed receipt — :2066-2080
- A centrally set minimum version blocks fiscalization until updated — :876-880

### Galeb (G-Winapp manual, https://aktivacija.efiskalizovan.rs/files/G_Winapp_korisnicko_uputstvo.pdf)
- `Pokreni Backup` copies all the app's databases; regular use is recommended — galeb/files-G_Winapp_korisnicko_uputstvo.txt:1188
- LPFR shows counters `NEPOSLATI` (not sent to PURS) and `ODBIJENI` (rejected by SUF) — galeb/files-Galeb_LPFR_uputstvo.txt:177-183 (https://aktivacija.efiskalizovan.rs/files/Galeb_LPFR_uputstvo.pdf)
- Mini ERP lists `Backup podataka` (product page) — galeb/galeb-softveri-galeb-mini-erp.txt:19 (https://www.galeb-electronics.com/galeb-softveri/galeb-mini-erp)

### Halkom (product page, https://halkom.rs/halkom-esir/)
- Local backup in the basic package, cloud backup in the higher ones — halkom/halkom-esir.txt:152,164,274

### Interpos
- Receipts made offline don't reach the ESIR's server; when the connection returns the user can choose to sync — interpos/dokumentacija-InterPos-tehnicka-dokumentacija.txt:175-180 (https://interpos.rs/dokumentacija/InterPos-tehnicka-dokumentacija.pdf); "one click" — interpos/uputstvo.txt:131 (https://interpos.rs/uputstvo/)

### ePOS
- Optional cloud gives "backup of the device"; account from support — epos/wp-content-uploads-2024-12-ePos-korisnicko-uputstvo.txt:1909 (https://www.epos.rs/wp-content/uploads/2024/12/ePos-korisnicko-uputstvo.pdf), epos/docs-spoljni-sistemi.txt:14

### Tezga (cloud only, no till database)
- Daily encrypted backup off the main infrastructure; restore to any moment of the last 7 days (product presentation) — tezga/tezga-ekasa-prezentacija.txt:745-751 (https://tezgafiskal.com/tezga-ekasa-prezentacija.pdf)
- Backups are tested; they don't replace the customer's own archive — tezga/sigurnost-i-zastita-podataka.txt:89
- The previous server version can be restored in seconds — tezga/teme-sla-ugovor-fiskalni-api.txt:75

### BokaPOS (web shop plugin)
- After a database restore, open advance chains are found from BokaPOS's own list, so they can be closed — bokapos/woocommerce-uputstvo.txt:93

## Compared with ECRS
- different: no user backup/restore of the whole till; a dead or reset till is rebuilt from the server under the same number — ADR-0006 "a replacement till". `admin.*` has backup and restore for support — ADR-0020
- same: encrypted database — ADR-0005
- same: backup before a migration, one transaction — ADR-0020 migration steps 2
- different: L-PFR copies unsent audit packages to USB and our backend; `fiscal.db` is never restored — ADR-0015
- we lack it: what happens when `esir.db` is damaged (decided only for `plus.db` and `fiscal.db`)
- we lack it (not found): where the till shows the count of records not yet sent to our server; `synced_at` and the back office count exist — ADR-0006
- conflict in our own text: ADR-0020 migration step 4 says a previous version can still read the database after rollback, step 5 says a part refuses to start on a newer database

## Edge cases worth handling
- Restoring an old copy of `esir.db` reuses running numbers; the server inserts `(till, number)` with `DO NOTHING`, so new receipts would be silently dropped and marked sent (inferred from ADR-0006; restore by Teron, maloprodaja.txt:1415)
- Restore or reinstall while receipts are unsent: they are lost to our server (ADR-0006 "The gap"; Teron's restore deletes current data)
- Restore brings back open advances or predračuni that were closed since, or loses them (bokapos/woocommerce-uputstvo.txt:93)
- Damaged `esir.db` with unsent receipts: salvage the unsent rows before replacing the file (inferred; ADR-0015 does this for `fiscal.db`)
- Uninstall or Android "Clear data" with unsent records (Teron api.teron.rs.txt:4533; ADR-0020 guards only unsent audit packages and keeps `esir.db`)

## Suggestions
- [Essential functionality] Integrity check of `esir.db` at start; on failure don't create an empty database silently, save and send the unsent rows, then rebuild as a replacement till
- [Essential functionality] Settle ADR-0020 steps 4 and 5: an older part must start on a newer database that only added things (e.g. a "oldest compatible version" stored in the database)
- [Essential functionality] Define what `admin` restore does with numbering (take the server's last ids, as a replacement till does) and with unsent rows
- [Recommended improvement] Show on the till the count and age of records not sent to our server, apart from `Neposlati računi` to PURS
- [Recommended improvement] Warn on uninstall or reset while `esir.db` has unsent records
- [Optional functionality] Manager's encrypted backup of unsent records to USB, for a shop long without internet

## Not documented
- All: behaviour on a damaged database; downgrade of a local program over a newer database
- Teron: what restore does with unsent receipts or receipt numbers
- Galeb: how to restore its backup
- Halkom, ePOS: how backup and restore work, how unsent data is shown
- Interpos: any backup
- BokaPOS: backup of its own server database (not found)
