# ESIR database protection (esir.db)

- Questions: Does any rule say how the ESIR's own database must be protected (power cut, encryption, backup, lost or damaged database)?
- Checked: 2027-01-01T17:48Z

## Rules
- None found for the ESIR's database: nothing on power loss, encryption, backup copies, or a lost/damaged database in guide v1.17, zakon, uredba, the internal-memory pravilnik, obaveze, or the TaxCore POS pages searched.
- "Memory keeps data without power" is an L-PFR item only: "Л-ПФР меморија је таква да јој није потребно енергетско напајање" — guide v1.17 §7.4.3, П15, page 32 (txt:1378-1381).
- AES-256 in the guide is for L-PFR audit data sent to SUF (Л-ПФР audit items П1-П3, txt:1465-1480), not for ESIR storage.
- Zakon čl. 8 st. 6: the manner of keeping and protecting data in the EFD's internal memory is set by the minister; that pravilnik (31/21, 99/21, čl. 2) refers to the Technical guide and covers data not yet transferred to SUF. The uredba gives that storage to the PFR (32/21 čl. 3 st. 1 tač. 7).
- What still binds the ESIR whatever the storage does: П16 journal for 30 days (guide §7.4.2, page 23); no omitting or changing mandatory data received from the PFR (§7.4.2 forbidden functions П2, page 23).
- After a power outage or printer failure TaxCore describes a reprint/copy for the buyer (sources/taxcore-en/Developing-a-POS.txt; reprint-after-print-failure.md); no storage requirement.

## Practice of other systems (not a rule)
- Not searched.

## Open
- Personal data in esir.db (buyer data, cashiers) falls under the data protection law; not checked here.
