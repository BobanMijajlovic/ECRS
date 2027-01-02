# Cashiers: login, PIN, rights, approval, shifts

- Questions: how do other systems handle cashier login, PIN, roles and individual rights, temporary approval by an authorised person, and shifts; which cases do we miss with two levels?
- Questions: can the till be used without cashiers (login or PIN off): default operator, what is printed as the cashier, can the list be opened, where the setting is and who may change it?
- Checked: 2027-01-02T10:05Z

Files are under `doc/competitors/sources/`. T-M = `teron/maloprodaja.txt` (https://doc.teron.rs/maloprodaja.html), T-H = `teron/horeca.txt` (https://doc.teron.rs/horeca.html, restaurants).

## How they do it
### Teron (retail)
- Pick the seller, then the PIN; start PIN always 1111. The administrator can switch to PIN only — T-M:110, 950
- PIN length 4 to 10 digits, administrator's setting — T-M:948
- `Automatsko logovanje`: no PIN and no turnover by cashier — T-M:112, 924
- `Automatska odjava nakon unetog računa`: logs out after each receipt; excludes the setting above — T-M:924-926
- A seller changes their own PIN on Info — T-M:787
- The first seller is the administrator: all rights, can't be deleted, the only one who opens Prodavci. Others can be deleted — T-M:1390-1392
- No named roles in the retail manual; a tick per right, grouped Račun, Transakcije, Info, Izveštaji, Podešavanja — T-M:1392-1398
- Rights in Račun: each receipt type, Prodaja, Refundacija, E-faktura, Nalog za rad, Popust na račun, Skidanje stavki sa računa, Promena cene, Novi artikal, Novi komitent — https://doc.teron.rs/assets/podesavanja-prodavac-prava-w.png
- Main menu items without any right are hidden; after login the seller lands on the first allowed screen — T-M:1400
- Approval: without the right to remove a line or change a price, an authorised worker types their PIN. They are shown on the receipt screen, can be logged out, and it lasts until the receipt is fiscalized — T-M:562-564
- Reports: turnover by cashier — T-M:737-743. No worker shifts in the retail manual

### Teron (restaurants)
- Roles Vlasnik, Menadžer, Konobar are presets; single rights can still be changed — T-H, "Uloge i prava radnika" (from 1766)
- After an app update, newly added rights must be switched on by hand for existing workers — T-H, same section
- Approval is for one action, or until the order is sent or dropped; who approved goes to the order history and Dnevnik događaja — T-H:1786
- A shift opens at the first login and stays open through logouts until closed; a worker without `Unos računa` has none — T-H:130
- Closing: expected cash against handed-over cash, a difference needs an explanation, a slip in two copies; needs the right `Zatvaranje smena` or approval — T-H:1086-1104
- A manager closes another's shift: that worker is logged out at the next action — T-H:400, 1086-1104
- Unpaid orders stay for others, or block closing, by setting; they can be moved to another worker — T-H:384, 1086-1104
- On the phone the PIN alone logs in, so two workers must not share one; all must change 1111 — T-H:595
- Too many wrong PINs on the phone block the entry for some seconds — T-H:648

### ePOS
- User types with allowed actions, and whether a password is needed; a new user can't get more rights than the one who creates them — `epos/wp-content-uploads-2024-12-ePos-korisnicko-uputstvo.txt`:1425-1429, p. 21, https://www.epos.rs/wp-content/uploads/2024/12/ePos-korisnicko-uputstvo.pdf
- User: name, type, password, card, picture; can be switched off or deleted. Built-in `admin`, start password 1234 — same:1436-1441, p. 22
- Login by the user's icon or by password; the password masked or visible — same:1442-1445, p. 22
- Logout after every receipt or on request, by setting; customers ask why the till keeps asking for the password — `epos/korisnicka-pitanja.txt`:895-905, https://www.epos.rs/korisnicka-pitanja/
- Cash state updated at shift opening and closing, with a comment and a history naming the cashier — manual:2126-2158, p. 32

### Galeb
- Windows ESIR: the current cashier is chosen in settings; add and remove only, no PIN or rights described — `galeb/files-G_Winapp_korisnicko_uputstvo.txt`:351-357, 1297-1301, https://aktivacija.efiskalizovan.rs/files/G_Winapp_korisnicko_uputstvo.pdf
- Devices with the mini ERP app: full administrator access or single functions, a 4-digit PIN typed twice — https://www.galeb-electronics.com/pitanja-korisnika/kako-kreirati-nov-nalog-korisnika-za-logovanje-na-uredjaj-kako-da-dodamo-novog-radnika-kasira (read online)
- Forgotten PIN: changed in the web back office with the owner's e-mail and password, else support by phone — https://www.galeb-electronics.com/pitanja-korisnika/zaboravili-ste-pin-od-korisnika-za-logovanje-na-kasu-ne-mozemo-da-otvorimo-kasu-izbacuje-pogresan-pin (read online)

### Halkom (product page only)
- Cashiers with PIN and permissions, administrator approval and a work log, cut-off by shift — `halkom/halkom-esir.txt`:246-270, https://halkom.rs/halkom-esir/
- Start package has one cashier, higher ones unlimited — same:154
- Restaurants: roles waiter and administrator, till lock, own report and cash handover — `halkom/halkom-esir-ugostiteljstvo.txt`:193-203, https://halkom.rs/halkom-esir-ugostiteljstvo/

### Tezga
- Roles administrator, menadžer, kasir; own username and password by e-mail invitation; turnover by shift and by cashier — `tezga/cesta-pitanja-o-fiskalnoj-kasi.txt`:143-145, 975-979, https://tezgafiskal.com/cesta-pitanja-o-fiskalnoj-kasi
- The activity log records who issued a receipt, gave a discount or made a refund — same:145
- Enterprise: rights per module, approvals, history of every change — `tezga/enterprise.txt`:521-527, https://tezgafiskal.com/enterprise
- API: `kasir` at most 50 characters; left out, it is the company name — `tezga/api-openapi.json`, https://tezgafiskal.com/api/openapi.json

### BokaPOS (remote trade only, web)
- Roles Vlasnik, Administrator, Operater, Posmatrač (read only), checked on the server for every action — `bokapos/docs-BokaPOS-Korisnicko-uputstvo.txt`:94-102, https://bokapos.rs/docs/BokaPOS-Korisnicko-uputstvo.pdf
- Suspending a member ends access at once; changes are in Istorija promena; each user sets their own cashier label — `bokapos/docs-BokaPOS-Uputstvo-za-konfiguraciju.txt`:173-181, p. 6, https://bokapos.rs/docs/BokaPOS-Uputstvo-za-konfiguraciju.pdf

### Interpos
- API only: optional `cashier`, a cashier's or shop's name — `interpos/api.txt`:262-264, https://interpos.rs/api/

## Use without cashier login
### Teron (retail)
- `Automatsko logovanje`, for one seller with no records per seller: the login screen is skipped, no PIN at start, no turnover by cashier — T-M:112, 924
- Where: Podešavanja → Osnovna podešavanja, off in the screenshot — T-M:912, https://doc.teron.rs/assets/podesavanja-osnovna-w.png
- Who: not stated. PIN length and PIN-only login are marked administrator only, this one isn't — T-M:924, 948-950; sections show by the signed-in worker's rights — T-M:904
- `Odjavi se` and `Promeni PIN` are hidden on Info while it is on — T-M:799
- A seller always exists: `Prodavac 1`, the administrator, can't be deleted — T-M:1390-1392. Automatic login signs in a seller rather than removing sellers (inferred from the name and T-M:799); which one isn't stated
- Local API: an example with no `cashier` sent was accepted on the sandbox (January 2024); the journal has the line `Касир:` with nothing after it, and the stored request has `cashier: null` — `teron/api.teron.rs.txt`:1291, 1507, https://api.teron.rs/
- Halkom's page about Teron says the same: automatic login for one seller — `halkom/teron.txt`:50, https://halkom.rs/teron/

### ePOS
- No switch for the login as a whole is described. The password is optional per user type; the built-in `administrator` type always needs it — manual:1425-1429, p. 21; `epos/docs-korisnici.txt`, https://www.epos.rs/docs/korisnici/
- So a user without a password can be made, signed in by tapping the name icon (inferred from manual:1425-1445, p. 21-22)
- Starts with one user, `admin`, password 1234 — `epos/docs-upoznavanje-sa-epos-fiskalnom-kasom.txt`:27, https://www.epos.rs/docs/upoznavanje-sa-epos-fiskalnom-kasom/
- Logout on request instead of after each receipt: the password is asked only after the app is closed — `epos/korisnicka-pitanja.txt`:891-899
- Where: Podešavanja → Korisnici (types, users, general settings) — manual:1422-1445, p. 21-22

### Galeb
- Windows ESIR: no login or PIN described; the current cashier is picked in settings (Korisnici), and that name is on every receipt — `galeb/files-G_Winapp_korisnicko_uputstvo.txt`:351-357, 1297-1301, p. 13, 51
- Devices with the mini ERP app: a PIN is set for each user; switching it off isn't described

### Tezga, BokaPOS, Interpos (web accounts, sign-in always needed)
- Tezga: the printed name is the signed-in account's, or the cashier set earlier on the device — `tezga/teme-uloge-u-fiskalnoj-kasi-radnik-menadzer-vlasnik.txt`:218-220, https://tezgafiskal.com/teme/uloge-u-fiskalnoj-kasi-radnik-menadzer-vlasnik
- Tezga API without `kasir`: company name on a sale, account name on a refund — `tezga/api-dokumentacija.txt`:483-485, 993-995, https://tezgafiskal.com/api-dokumentacija.pdf
- BokaPOS: `cashier.id` is required, and may name a system (`web-shop`) instead of a person — `bokapos/api-prodaja.txt`:49, `bokapos/api-konvencije.txt`:27
- Interpos: `cashier` optional; what is printed without it isn't stated — `interpos/api.txt`:262-264

## Compared with ECRS
- same: work without login, no PIN and no report by cashier, as in Teron — ADR-0023
- different: ours is off by default; Teron's login is on until automatic login is chosen — ADR-0023
- different: with login off our receipts have no cashier; the others document a name (Galeb, Tezga) or don't say (Teron's screen) — ADR-0023, `answers/cashier-field.md` in fiscalization-serbia
- different: with login off our cashiers can't be reached; no competitor documents such a block — ADR-0023, amendment 2027-01-02
- different: our switch is on the Kasiri page; Teron's is in the basic settings, apart from Prodavci — ADR-0023
- same: start PIN 1111, login can be off, PIN-only login, forgotten PIN reset on the web — ADR-0023
- same: the core checks rights and the UI only hides — ADR-0020
- different: we deactivate, Teron and ePOS also delete; ours keeps the receipts' history — ADR-0023
- different: the PIN is exactly 4 digits; Teron lets it be 4–10 — ADR-0023
- different: another Menadžer may manage cashiers; in Teron retail only the first seller — ADR-0023
- different: price change and refunds are open to every cashier; Teron has a right for each — ADR-0020 (user's decisions 2026-12-14 and 2026-12-22)
- we lack it: rights per cashier, and one-time approval by PIN — ADR-0023 (open, later)
- we lack it: shifts with cash handover; our sessions give time worked, Presek stanja gives the day, not the cashier — ADR-0023 (open), ADR-0024
- our own documents disagree: ADR-0023 says the levels differ only in cashiers and a Kasir opens every other screen; ADR-0011, ADR-0020, ADR-0028 and ADR-0039 make other things manager only
- gap: login is asked only for the sale screen and Kasiri (ADR-0023), so it isn't said how a manager-only tab learns the level when no one is logged in. For a Kasir only Fiskalni procesor is decided: the tab opens, the manager's buttons are disabled with `Samo menadžer.` (ADR-0011)

## Edge cases worth handling
- Login is turned on by someone who doesn't know a Menadžer's PIN: Prodaja and Kasiri both ask for it, and only a Menadžer can turn it off. The `1111` warning is in the list, behind that PIN (inferred from ADR-0023; ePOS and Teron publish the start password in the manual)
- No active Menadžer while login is off: ADR-0023 says the list tells why the switch is refused, but the list is no longer shown; the message has to be on the switch's page
- A receipt without a cashier: the line `Касир:` empty or left out — Teron's API example prints it empty
- A cashier is made inactive (on the web or another till) while logged in — BokaPOS suspension, Teron restaurants' shift closed by a manager
- A session ends in a way other than logout or takeover: power cut, restart, login turned off, cashier deactivated. ADR-0023 names only two endings (inferred from the above and T-H:648)
- The cashier changes while a receipt is open — open in ADR-0023; Teron moves unpaid orders between workers only in restaurants
- Repeated wrong PINs — T-H:648; "later" in ADR-0023
- Approval by another person: store who approved, next to who sold — T-H:1786
- New rights in an update need a default for existing cashiers — T-H, "Uloge i prava radnika"
- A cashier gives another more rights than they have — ePOS; can't happen with our two levels

## Suggestions
- [Requires clarification] Before login is turned on, ask for a Menadžer's PIN (and tell a first-time user it is 1111), so nobody locks the till by accident
- [Requires clarification] `Касир:` empty or no line when login is off; check on the SUF test card (already open in `cashier-field.md`)
- [Optional functionality] A fixed name for the receipt while login is off (shop name, as Tezga's API does); our decision is no cashier, so only if the test card or PURS asks for one
- [Requires clarification] One list of what is Menadžer-only, and ADR-0023 brought in line with ADR-0011, 0020, 0028 and 0039
- [Requires clarification] What a manager-only tab does when no one is logged in, and whether the Fiskalni procesor rule for a Kasir holds for all of them; asking for a Menadžer's PIN for that one action is Teron's pattern
- [Essential functionality] More session endings than logout and takeover, and what happens to a logged-in cashier who is deactivated
- [Essential functionality] Decide what happens to an open receipt when the cashier changes
- [Recommended improvement] A short pause after several wrong PINs; it needs no column in the cashiers table
- [Optional functionality] Logout after each receipt, off by default (ePOS's FAQ shows it annoys when unexpected)
- [Future consideration] Rights per cashier, with levels as presets and a default for new rights
- [Future consideration] Shifts with expected and handed-over cash, a reason for a difference; separate from login sessions, since a shift outlives a logout
- [Future consideration] History of changes to cashiers (BokaPOS, Tezga Enterprise); already "later" in ADR-0023

## Not documented
- Login off, Teron: which seller is signed in, what is printed as the cashier, whether Prodavci stays open, who may change the switch
- Login off, ePOS: a switch for the whole login; Halkom's own ESIR: any way to work without a PIN; Galeb: the PIN off on devices, a default user
- Teron retail: whose name is printed on the receipt after an approval, whether the approval is logged, what an open receipt does at a cashier change, what happens after repeated wrong seller PINs
- ePOS: the list of actions a user type can allow, approval by another user, whether a password must be unique
- Galeb: approval, shifts, wrong PINs; the Windows manual has no PIN for cashiers
- Halkom: how permissions, approval and shifts work, only that they exist
- Tezga: what each role may do, how a shift opens and closes, PIN login
- BokaPOS: shifts, approval. Interpos: users, roles, PIN, shifts
- All: how a cashier's PIN is stored
