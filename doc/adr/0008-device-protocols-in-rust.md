# ADR-0008: Device protocols in Rust, Kotlin only as transport

- Status: Accepted. Amended 2026-12-01 (ESC/POS, Serbian letters, printer profiles, test print,
  one printer driver with per-platform transports, scanners), 2026-12-12 (scale labels,
  ADR-0036)
- Date: 2026-11-29
- Related: ADR-0020 ("Devices": finding and choosing printers, errors, roles)

## Context

Printers, cash drawers and scales must behave the same on every platform. On Android,
Bluetooth sockets, USB permissions, vendor printer SDKs and the camera are reachable only
through Java/Kotlin APIs.

## Decision

- Rust owns all device logic:
  - ESC/POS rendering and QR codes
  - the print queue, chunking, retries and reconnecting
  - printer status (paper out, cover open)
  - device settings (stored in SQLite)
- **One printer driver for every platform.** Only the last step, moving the bytes, differs:

  ```
   print job (blocks) or receipt
          │
   1. layout: width, fonts, QR size              ┐
   2. ESC/POS bytes, or an image with our font   │ Rust, one implementation
   3. printer profile: code pages, cut, status   ┘ for every platform
          │
   4. transport: only moves bytes                ← the only part per platform
  ```

- The platform only implements a transport. Two optional parts are for built-in printers,
  which report status through their SDK, or accept only images:

  ```rust
  pub trait PrinterTransport: Send + Sync {
      fn open(&self) -> Result<(), DeviceError>;
      fn write(&self, data: &[u8]) -> Result<(), DeviceError>;
      fn read(&self, max: u32, timeout_ms: u32) -> Result<Vec<u8>, DeviceError>;
      fn close(&self);
      /// Built-in printers report status through their SDK, not through ESC/POS bytes.
      fn status(&self) -> Option<PrinterStatus> { None }
      /// For printers that accept only images (e.g. PAX), not raw ESC/POS.
      fn print_image(&self, _image: &MonoImage) -> Option<Result<(), DeviceError>> { None }
  }
  ```

- **Transports per platform:**

  | Platform | Transports |
  |---|---|
  | Windows | spooler RAW, the USB printer device, COM port (also Bluetooth), TCP 9100 |
  | Linux | CUPS raw, `/dev/usb/lp*`, Bluetooth socket (BlueZ), TCP 9100 |
  | Android | TCP 9100 (pure Rust, the same code as on the PC), Bluetooth socket and built-in printers (a few tens of lines of Kotlin that only pass bytes) |

| Device | Desktop | Android |
|---|---|---|
| Network printer (TCP 9100) | Rust | Rust |
| USB printer / USB-serial | Rust. Windows: the spooler in RAW mode, or the USB printer device (`usbprint`) directly; never `rusb`/WinUSB, which would replace the maker's driver. Linux: `/dev/usb/lp*` or CUPS raw. USB-serial: `serialport` | Kotlin gets the USB permission and passes the file descriptor; Rust drives it |
| Built-in serial port | Rust | Rust, if the vendor allows access |
| Bluetooth Classic (SPP) | Rust | Kotlin socket as a byte pipe |
| Built-in printer (Sunmi, iMin, Telpo, PAX) | — | Kotlin adapter per maker: passes raw ESC/POS, reads the SDK status, or prints an image (below) |
| Camera barcode scan | — | Kotlin (CameraX + ML Kit), in the UI |
| Keyboard scanner (USB or Bluetooth HID) | keyboard input into the UI | keyboard input into the UI |
| Scanner in COM mode, Bluetooth serial (SPP) | Rust, serial port | Rust, Bluetooth socket (Kotlin byte pipe) |
| Scanner in HID POS mode | Rust (`hidapi`) | later |
| Built-in scanner (Sunmi, Zebra, Urovo, Honeywell) | — | Kotlin receives the maker's broadcast in the ESIR core's APK |

### Thermal printers: ESC/POS

- **We implement ESC/POS,** in our own `escpos` crate. Epson defined it, and almost every
  receipt printer follows it: Xprinter, HPRT, Rongta, Bixolon, Citizen, Sewoo, Sam4s, and the
  Sunmi built-in printers.
- **Commands we use:**

  | Need | Command |
  |---|---|
  | Start, reset | `ESC @` |
  | Bold, underline, size, alignment | `ESC E`, `ESC -`, `GS !`, `ESC a` |
  | Code page | `ESC t n` |
  | Feed, cut | `ESC d`, `GS V` |
  | Cash drawer | `ESC p` |
  | Image (logo, QR, text drawn as an image) | `GS v 0` |
  | Barcode | `GS k` |
  | QR, natively (only where the profile allows) | `GS ( k` |
  | Status: no paper, cover open, offline | `DLE EOT` |

- **Other protocols only when needed:** Star printers through their ESC/POS mode (StarPRNT
  later), label printers (TSPL, ZPL) later and only for non-fiscal labels, Sunmi and iMin
  through the maker's SDK (table above).

### Built-in printers (Android POS devices)

- **They use the same driver.** The Kotlin adapter per maker only passes bytes, reads the
  status, or prints an image Rust has drawn:

  | Maker | Raw ESC/POS | Status | Paper width readable | Notes |
  |---|---|---|---|---|
  | **Sunmi** (V2, V3, T2, D2) | yes (`sendRAWData`) | yes: no paper, cover open, overheated | yes (58 or 80 mm) | "Transaction" mode reports whether each job really printed |
  | **iMin** | yes | yes | yes | similar to Sunmi |
  | **Telpo** | partly, through its SDK | yes | from the model | |
  | **PAX** (card terminals) | usually no | yes | from the model | only images (`print_image`) |
  | Others with an internal serial port | yes, directly | yes, ESC/POS | from the profile | |

- **Sunmi without its SDK:** every Sunmi device has a virtual Bluetooth printer,
  "InnerPrinter", that accepts ESC/POS like an external Bluetooth printer. So the Bluetooth
  transport prints on Sunmi with no Sunmi code. The SDK adapter is added later, for the
  status and the print confirmation. Whether iMin and Telpo have the same is checked in the
  lab.
- **Serbian letters:** where raw ESC/POS works, our normal text modes. Where it doesn't
  (PAX), the whole receipt as an image, which is fast because the printer is inside the
  device. The makers' own fonts aren't relied on until the lab confirms them.
- **What to watch:**
  - each maker is a separate adapter, and SDK versions differ by model and firmware. Sunmi
    first, then iMin
  - handheld devices (Sunmi V2, V3): 58 mm, small rolls, no cutter; the profile turns
    cutting off
  - overheating on long prints: `PRINTER_NOT_READY` with that reason, and the job continues
    when the head cools
  - the maker's printer service can restart: the adapter reconnects to it
  - payment terminals (PAX) share the printer with the card-payment app: the adapter waits
    until the printer is free, so jobs never mix
- **A new device maker needs only** a small Kotlin adapter (or none, if it has a virtual
  Bluetooth printer) and a profile in the data file.
- **In the lab:** a Sunmi handheld (58 mm), a Sunmi desktop (T2, 80 mm with a cutter) and an
  iMin.

### Serbian letters

- Receipts mix Cyrillic from the PFR ("ФИСКАЛНИ РАЧУН") and Latin with č, ć, š, ž, đ in
  names. The usual Russian code page (CP866) has no ђ, ћ, џ, љ, њ, ј.
- **Three text modes, tried in this order:**

  | Mode | How | Speed | For |
  |---|---|---|---|
  | `codepage` | Windows-1251 for Cyrillic, Windows-1250 (or CP852) for Latin. The core picks a code page for each run of characters and switches with `ESC t n`, also in the middle of a line | fast, also over Bluetooth | most printers |
  | `mixed` | Text as above, but a line with a letter the printer lacks is drawn as an image | fast | printers missing one code page |
  | `image` | The whole receipt drawn as one image with our font, QR included | slower: about 150 KB for an 80 mm receipt, several seconds over Bluetooth | unknown or problem printers, and the default without a profile |

- **Letters are never replaced** (ć → c, đ → dj). The ESIR may not change fiscal data, so a
  letter the printer lacks is drawn, never changed. The same holds for non-fiscal jobs.
- **Our font** has full Cyrillic and Serbian Latin and is shipped with the ESIR core. The
  same drawing code serves A4 (ADR-0020).
- **Later, if needed:** uploading the missing letter shapes into the printer (ESC/POS
  user-defined characters) at start, so more printers can stay in `codepage`.

### QR code

- **Drawn by the ESIR core as an image by default,** so its size is exact on every printer:
  thermal printers print 8 dots per millimeter, so 45 mm is 360 dots. The guide requires 40
  to 50 mm (16 П12).
- Native `GS ( k` only where the printer's profile says it draws the right size.

### Printer profiles: data, not code

- What differs per model is a **profile** in a signed data file that comes with updates, so
  a new printer needs no ESIR core release:

  ```json
  { "model": "TM-T20III", "match": { "mfg": "EPSON", "mdl": "TM-T20III" },
    "paper": "80mm", "dotsPerLine": 576,
    "codepages": { "cp1251": 46, "cp1250": 45, "cp852": 18 },
    "textMode": "codepage", "qr": "raster",
    "cut": true, "drawer": true, "status": "dle-eot" }
  ```

- A printer is matched by its USB name or IEEE 1284 Device ID (`MFG:EPSON;MDL:TM-T20III;`).
- **No profile:** a safe default: `image` mode, QR as an image, no status, no cut. Only the
  width comes from the manager.
- **The profile only suggests.** What the manager chooses (the width, letters as image) is
  saved in the device settings and wins.

### Test print

- **Two different things:**
  - **The test page, for customers:** a manager prints one fixed page to see that the
    printer works. Nothing to answer.
  - **The lab test, for us, when we test the software:** the full check below, with
    questions and scans. Customers never see it; where it lives is decided in the UI design.
- **Neither is ever a receipt:** it doesn't go through the PFR, isn't in the journal, and
  carries "ТЕСТ ШТАМПЕ / TEST ŠTAMPE" at the top and the bottom. It never shows the fiscal
  start or end lines (ADR-0020, `PRINT_FISCAL_CONTENT`). It is written to the device log.

#### The test page (customers)

- In **Settings → Devices,** for a manager and our support: "Print test page".
- It prints the printer's name, the ruler, one full-width line, every letter (below), and a
  QR code. The manager sees that it looks right, and picks the paper width (ADR-0020).
- If the letters look wrong, one switch, "Print letters as image", sets the `image` text
  mode for that printer.
- Everything else (code pages, QR mode, cut) comes from the printer's profile, which our lab
  has tested. A printer without a profile uses the safe defaults above.

#### The lab test (us)

- **For now: one page to try different printers** ("Printer lab"). We need it; **where it
  lives and how it looks is decided later, in the UI design** (open item in
  `doc/PLANNING.md`):

  | On the page | Does | ESIR core |
  |---|---|---|
  | The list of printers found | every printer the core sees, with its connection, profile and status | `devices.printers.list` |
  | Printer type | **Thermal 56/58 mm, Thermal 80 mm, Thermal 112 mm, A4**, then the text mode `codepage`, `mixed` or `image` | – |
  | "Print test page" | the full test page below | `devices.printer.test` |
  | "Print sample receipt" | a real receipt of a chosen type, issued on `suf-sim` or the sandbox, never in production, and printed the normal way. A test print never contains fiscal lines | the normal `receipt.issue`, with the ESIR core connected to a test PFR |
  | Status | what the printer reported: ready, no paper, cover open, offline | the status in the answer |
  | "Open drawer", "Cut" | tries the drawer and the cutter | `devices.drawer.open`, `devices.printer.test { parts: ["cut"] }` |

  - We plug in a printer, pick it, try the settings, and note what works. That is enough to
    start the printer profiles.
- **Later:** the questions, the barcode and QR scans, and the release report (below and
  "Testing printing") are added to the same page.
- **Who:** our testers, against a normal ESIR core. Used when we test a release and when we add or change a printer profile.
- **What it prints, from top to bottom:**
  1. the printer's name, connection, profile (or "no profile"), the ESIR core version, the
     date and time
  2. the ruler:
     ```
     |-- 56/58 mm --|
     |------- 80 mm -------|
     |------------ 112 mm ------------|
     ```
  3. one full-width receipt line for the chosen paper, e.g. `1234567890…` to the last
     column
  4. **every letter**, in the chosen text mode: the whole Serbian Cyrillic and Latin
     alphabets, upper and lower case, then digits and the symbols that appear in names and
     amounts:
     ```
     АБВГДЂЕЖЗИЈКЛЉМНЊОПРСТЋУФХЦЧЏШ
     абвгдђежзијклљмнњопрстћуфхцчџш
     ABCČĆDĐEFGHIJKLMNOPRSŠTUVZŽ QWXY
     abcčćdđefghijklmnoprsštuvzž qwxy
     0123456789 .,:;-–/()%+*=#&@ „" €
     ```
  5. bold, double width, double height, underline, left, center and right
  6. a QR code at the size receipts will use, with "40–50 mm" under it to measure, and a
     test text inside (never a verification URL)
  7. barcodes: EAN-13 and Code 128, each with its value printed under it
  8. the logo, if one is set
  9. what the core read back: status, paper, cover. Then the cut
- **Then the lab screen asks the tester,** and the answers are saved:

  | Question | If "no" |
  |---|---|
  | Which ruler line is the last one printed whole? | sets the paper width |
  | Is the full receipt line on one line? | a smaller font, or a narrower width |
  | Are all letters correct? (Checked line by line) | the next text mode (`codepage` → `mixed` → `image`), and print again |
  | Does the barcode scan? (Automatic with a scanner) | a larger barcode module, and print again |
  | Does the QR code scan, and is it 40–50 mm? (The scan is automatic; the size is measured) | QR as an image, or a size correction, and print again |
  | Did the paper cut? | cut off in the settings |

- **The barcodes and the QR code are checked by scanning them:**
  - After printing, the UI asks: "Scan the barcode", then "Scan the QR code".
  - The scan arrives the usual way: from a keyboard scanner into the UI, from a serial
    scanner through the ESIR core, or from the camera. During the test it isn't added to a
    cart. The value is compared with the printed one, so the answer is automatic: a match is
    "yes".
  - This tests two devices at once: the printer prints a readable code, and the scanner reads
    it. A scanner that reads only 1D codes passes the barcode and skips the QR.
  - No scanner, or no match after a few tries: the tester answers by hand, and the result
    notes it.
- **The cash drawer has its own test button,** because it opens the drawer.
- **Commands:**
  - `devices.printer.test { key, paper?, textMode?, parts? }` prints it and returns the job,
    the status read back, and the barcode and QR values printed. `parts` prints only some
    sections, e.g. only the letters.
  - `devices.scanner.capture { timeoutMs }` returns the next scan from a scanner the ESIR
    core drives, without adding it to a cart.
  - `devices.drawer.open` opens the cash drawer.
  - `devices.printer.set { role, key, paper, textMode? }` saves the printer for a role.
  - The commands are the same in every ESIR core. Only the screen that uses them fully is
    ours: the customers' ESIR app shows only the test page.
- **The result goes into the printer profile** (code pages, text mode, QR mode, cut) and
  into the release report (Testing printing, below). So what we find in the lab reaches
  every customer with that printer, with no test on their side.

### Scanners

- **How a scan arrives:**

  | Kind | Who reads it | PC | Android |
  |---|---|---|---|
  | **Keyboard scanner** (USB or Bluetooth HID), the most common | **the UI**: it types into the window in front, then Enter | ✓ | ✓ |
  | **COM mode** (USB virtual serial port) | **the ESIR core** | ✓ recommended for shops | – |
  | **HID POS mode** (USB, not a keyboard) | **the ESIR core** | ✓ | later |
  | **Bluetooth serial (SPP)** | **the ESIR core** | ✓ | ✓ |
  | **Built-in** (Sunmi, Zebra, Urovo, Honeywell handhelds) | **the ESIR core's APK**, from the maker's broadcast | – | ✓ |
  | **Camera** | **the UI** (CameraX + ML Kit) | – | ✓ |

  - Most scanners switch between keyboard, COM and HID POS mode by scanning a setup barcode
    from the maker's manual.
- **One path for every scan:**
  - What the ESIR core reads becomes the event `scanner.scanned { code, symbology, source }`,
    sent only to the UI that holds the `register` role (ADR-0020).
  - Keyboard and camera scans are caught by the UI directly.
  - **The UI decides what a scan means on the current screen:** add to the cart
    (`cart.add_item { barcode }`), fill a search field, or find a receipt for a refund. The
    ESIR core then checks it as usual, and finds the item as in ADR-0013 (exact, as a full
    GTIN, without the check digit).
- **Keyboard scanners and the Serbian keyboard layout:**
  - A keyboard scanner sends key positions, not characters. With the Serbian Latin layout Y
    and Z are swapped and some symbols differ; with the Serbian Cyrillic layout letters
    arrive as Cyrillic. Digits (EAN) are fine, letter codes (Code 128) come out wrong.
  - **The UI reads the physical key** (`KeyboardEvent.code` in React, the key code in
    Kotlin), not the typed character, and rebuilds the code as on a US keyboard. So every
    layout works.
- **Telling a scan from typing (keyboard scanners):**
  - A scan is fast, under about 30 ms between characters, and ends with Enter. A person
    types much slower.
  - On the sale screen the UI catches scans everywhere, even with the cursor in another
    field.
  - Better: the scanner sends a prefix (e.g. F12) before each code, so a scan is never taken
    for typing. Our setup sheet sets it (below).
  - If the ESIR window isn't in front, the scan goes to another program and is lost. Kiosk
    mode prevents it; COM mode avoids it.
- **The same code twice within 300 ms** is one scan. Cheap scanners sometimes send twice.
- **Codes we understand:**

  | Code | Use | To the PFR as `gtin` |
  |---|---|---|
  | EAN-13, EAN-8, UPC-A, UPC-E, ITF-14 | products (the guide requires GTIN, 11 П5, 10 П11) | yes, the full GTIN with its check digit (ADR-0013) |
  | **Scale labels:** EAN-13 starting with a prefix 20–29 the shop has on (ADR-0036), e.g. `21 00206 01250 K` | item code plus weight (v1) | **no** (our assumption: these codes aren't globally unique; PURS-QUESTIONS.md, question 18) |
  | Code 128, Code 39 | internal codes, shelf labels | no |
  | GS1 DataMatrix or QR (pharmacies, food) | the GTIN plus expiry date and batch | the GTIN part only |
  | **Our receipt's QR code** | a refund: scan the customer's receipt | – |

- **Scale labels need a shop setting:** decided in ADR-0036 (2026-12-12): a switch per prefix
  20–29 in Podešavanja artikala, all on by default, and one format in v1 (5-digit code, mass
  in grams). The ESIR core reads the item code, finds the item by barcode, then by PLU, and
  takes the weight as the quantity. Price labels are never read (ADR-0036).
- **A refund by scanning the receipt:** the ESIR core finds the receipt by its verification
  URL in its own journal and fills in the reference number. It works for receipts from the
  same company's ESIRs.
- **An unknown code:** `ITEM_NOT_FOUND`. A manager gets "Add new item" with the code filled
  in. Two items found: `ITEM_AMBIGUOUS` (ADR-0013), and the cashier picks one.
- **The scanner test,** in Settings → Devices, for a manager and our support: "Scan any
  code" shows what arrived: the code, its type, its source, and how fast it came. A wrong
  layout or a missing Enter shows at once.
- **Setup sheet:** for the scanners we recommend, a printable page of setup codes: add
  Enter, add the F12 prefix, switch to COM mode, send the check digit.
- **In the lab:** a cheap USB scanner, a 2D scanner (QR, DataMatrix), a Bluetooth scanner and
  a Sunmi handheld. Each on Windows with the Serbian Latin and Cyrillic layouts, and every
  code type above.

### Testing printing

Every paper size is tested on every change, without a printer, and on real printers in our
lab before a release.

- **1. Automatic, in CI, for every paper size:**
  - **The matrix:** every receipt type (ПП, ПР, КП, КР, РП, РР, ОП, ОР, АП, АР) × every paper
    (58, 80, 112 mm, A4) × every text mode (`codepage`, `mixed`, `image`).
  - **The input:** stored PFR responses from the sandbox and `suf-sim`, plus hard cases: the
    longest company name, a long item name, 100 items, Cyrillic and Latin on one line, all
    Serbian letters, `€`, large amounts, and a refund with a reference number.
  - **Thermal:** an ESC/POS reader in our tests (`escpos-render`, test-only) turns the bytes
    we send back into a picture, the way the printer would print them. It only needs the
    commands we use. Then:

    | Check | How | Fails when |
    |---|---|---|
    | Lines fit | no line wider than the paper's dots (58 mm 384, 80 mm 576, 112 mm 832) | a line wraps or is cut |
    | Content unchanged | the text read back from the bytes, through the code page, equals the PFR's text | a letter is lost or replaced |
    | QR size | the QR picture is 320–400 dots (40–50 mm at 8 dots per mm) | outside 40–50 mm |
    | QR content | decoded from the picture (`rqrr`) equals the verification URL | it doesn't decode or differs |
    | Barcode | decoded from the picture equals its value | it doesn't decode |
    | Start and end lines | the fiscal start and end lines are where the guide wants them | missing or moved |
    | Looks the same as before | the picture compared with the approved one (snapshot) | anything changed |

  - **A4:** the PDF is checked the same way: A4 page size, the text taken out of the PDF equals
    the PFR's text, the QR code is 40–50 mm and decodes.
  - **The connections:** fake printers on Windows and Linux CI machines: a TCP 9100 server
    that records the bytes, a virtual serial pair (com0com, `socat`), a Windows printer
    printing to a file, and a raw CUPS queue to a file. The recorded bytes must equal what the
    core sent.
  - **Screen and PDF match the paper:** `receipt.render` as PNG and PDF is compared with the
    printed picture of the same receipt.
  - **Refund copy:** a cash refund always produces a refund copy (КР) right after it; a refund
    to a card never does.
  - **Restart:** the ESIR core is stopped in the middle of a job, and after the restart each
    kind of job does what ADR-0020 says ("The print queue survives a restart").
  - **Printer problems:** the fake TCP printer answers `DLE EOT` with no paper, cover open or
    offline, so `PRINTER_NOT_READY`, `PRINT_FAILED` and the copy through the PFR (ADR-0020)
    are tested.
  - **Every printout that changes looks different in the snapshot,** so a change to the
    receipt is visible in review and labeled `fiscal-impact`.
- **2. The lab, on real printers, before each ESIR core release and when the profiles
  change,** with the lab test (above):
  - At least one printer for each size and connection, for example:

    | Printer | Paper | Connection |
    |---|---|---|
    | Xprinter XP-58 | 58 mm | USB |
    | Epson TM-T20III | 80 mm | USB (Windows driver), network |
    | Bixolon or HPRT | 80 mm | Bluetooth |
    | a 112 mm model | 112 mm | USB |
    | a PCL laser printer | A4 | network |
    | a cheap driver-only printer | A4 | USB (Windows) |
    | Sunmi built-in | 58 mm | Android SDK |

  - On each: the test print with its scans (above), then a sample receipt of every type.
  - **Bluetooth printers also get:** a full 8-hour shift, the printer switched off and on,
    walking out of range and back, the tablet going to sleep, a low printer battery, and
    Bluetooth switched off in the middle of a receipt.
  - **Sample receipts for PURS come from here:** the application needs sample receipts with
    a scannable QR code for each type, for every paper size we support.
- **3. The result is a report per release,** kept with the release:

  ```
  ESIR core 1.3.0, printer profiles 2026-12-01
  automatic   58 mm  passed   80 mm  passed   112 mm  passed   A4  passed
  lab         Xprinter XP-58     58 mm   USB        codepage  passed
              Epson TM-T20III    80 mm   USB, LAN   codepage  passed
              Bixolon SPP-R310   80 mm   Bluetooth  mixed     passed
              HP LaserJet (PCL)  A4      LAN        -         passed
  ```

  - An ESIR core release is blocked when any automatic check fails.
  - A lab failure on one printer blocks only that printer's profile, and the printer is
    marked in the recommended list.

### To check in the device spike (ADR-0020, spike 2)

- The code page numbers of Epson, Xprinter, HPRT, Bixolon and Sunmi, and whether switching in
  the middle of a line works.
- How long an `image` receipt takes over USB, the network and Bluetooth.
- The QR size and scanning on 58 mm paper.

## Consequences

- About 95% of the device code is shared and tested in Rust.
- Serbian letters work on every printer that can print images, and fast on printers with the
  right code pages.
- A new printer model is supported with a profile, without an ESIR core release.
- Every printer profile is tested in our lab before it reaches customers.
- The Kotlin transport classes are small (tens of lines) and contain no logic.
- One printer driver serves Windows, Linux and Android; a new platform or device maker adds
  only a transport.
- Every new vendor SDK needs its own small Kotlin adapter.
- iOS, if added (ADR-0004), has no Bluetooth Classic (SPP) without Apple's MFi program. Only
  BLE and network printers would work there.
