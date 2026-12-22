# Own advance number (e.g. "K1-15") and what the chain must reference

- Questions: Is an ESIR-own advance number required/forbidden? How do other systems identify an advance? Which АП must ПП/АР reference; is the first АП's number needed later?
- Checked: 2026-12-14T10:05Z

## Rules
- No rule requires or forbids an ESIR-own advance number. Law, pravilnik, guide v1.17 and PURS help say nothing about one; identification is only by PFR number (unique receipt number) — grep of sources, nothing found.
- Pravilnik 31/21 čl. 11 st. 1 tač. 2: ПП paid by advance "када се исказује позив на јединствени редни број једног или више рачуна за аванс"; tač. 3 copy -> ПП/АП; tač. 1 refund -> sale — sources/pravilnik-vrste-fiskalnih-racuna-31-21.txt:183-205
- Chain: each next АП references the previous АП; АР references the LAST АП; final ПП references the АР — guide v1.17 §9.1.1 p.41 (txt:1796-1830); obaveze-obveznika-2025-01 Стр.20-21
- Final ПП advert field: "обавезно уноси број и датум последњег рачуна Аванс-Продаја" (last АП, not the first) — guide p.41; obaveze Стр.21
- Reference number = PFR number of the referenced receipt — purs-help-sr/Референтни-број.txt:2; each receipt except the first must carry it (:140-141), "први претходни рачун ... односно последњи рачун" i.e. the previous one in the chain
- The first АП's number is required nowhere later; it is reachable only by walking the reference chain back. Series = same buyer, same goods (Референтни-број.txt:142), no field check described.
- Advert field is mandatory for advances (class 3); on АП the cashier may list the advance items at buyer's request — guide p.41. Free text, so printing an own number there is not excluded (see ap-receipt-number-format.md).

## Practice of other systems (not a rule)
- Web search found no manual of Galeb, HCP, Sparkom, Teron or Fiskal 365 describing how they identify an advance; not settled. Only general descriptions (ПП must cite the advance receipt number): https://biznis.rs/preduzetnik/porezi/kako-funkcionise-fiskalizacija-pri-kupovini-na-rate/

## Open
- How other ESIRs list open advances: not in docs.
- Reference variants for several АР: PURS-QUESTIONS 26. АР buyerId: 25.
- Whether SUF checks that the referenced АП is the last/open one: not documented.
