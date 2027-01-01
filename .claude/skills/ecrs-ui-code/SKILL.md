---
name: ecrs-ui-code
description: Use when writing, changing or reviewing UI code of ECRS - React/TypeScript in the Tauri app or Kotlin/Compose on Android - a component, a store, a call to the ESIR core, a listener of its events. Holds how that code is written, that state lives in one store per area kept fresh by the core's events, and that no fixed string (a command name, an event name, an error code, a value of a fixed list, a route) is typed where it is used - each lives once in the `constants` folder, in the file of its area. How a screen looks is not here - that is `ecrs-screens`.
---

# ECRS UI code rules

The UI code reads the same in React and in Kotlin: the same areas, the same names, and no
fixed string typed where it is used. These rules hold for both; where the two languages
write a thing differently, both forms are given.

How a screen looks is `ecrs-screens`. What the UI may decide (nothing: it shows the state
the core sends and sends commands) is ADR-0020, "The UI decides nothing", and ADR-0042.

## 1. Fixed strings live in `constants`

Decided by the user, 2027-01-01.

**Fixed string**: a string the program sends, receives or compares, which a person never
reads and a translation never changes: a command name (`cashier.create`), an event name
(`cashier.changed`), an error code, a value of a fixed list (a role, a payment type), the name
of a Tauri function or event, a route, a key of the store. Detected by a quoted string with
such a value anywhere outside the `constants` folder. → Put it into `constants`, use the
constant.

1. **One folder**: `src/constants/` in the React app, the package `constants` in the Kotlin
   app. Nothing else is in it: no function, no type of its own, no text.
2. **One file per area, named as the area in the singular**: `cashier`, `cart`, `receipt`,
   `payment`, `license`. The area is the thing the strings are about, not the screen that
   uses them. The file is named as
   the core's prefix on the wire (`cashier.*` → `cashier`).
3. **Inside, one object per kind of string**, named area + kind, the same kinds in every
   file that has them:

   | Kind | Holds | React | Kotlin |
   |---|---|---|---|
   | command | what the UI sends | `CASHIER_COMMAND` | `CashierCommand` |
   | event | what the UI listens to | `CASHIER_EVENT` | `CashierEvent` |
   | error | the codes the core answers with | `CASHIER_ERROR` | `CashierError` |
   | a fixed list | its values | `CASHIER_LEVEL` | `CashierLevel` |

   ```ts
   // src/constants/cashier.ts
   export const CASHIER_COMMAND = {
     create: 'cashier.create',
     list: 'cashier.list',
   } as const satisfies Record<string, CommandType>

   export const CASHIER_EVENT = {
     changed: 'cashier.changed',
   } as const satisfies Record<string, EventType>
   ```

   ```kotlin
   // constants/Cashier.kt
   object CashierCommand {
       const val CREATE = "cashier.create"
       const val LIST = "cashier.list"
   }
   ```

   (The names above show the shape; the real commands and events are those of `esir-api`.)
4. **A single string with no siblings** is still in its area's file, as one constant, not in
   a file of leftovers. No `common`, `misc` or `index` file of constants.
5. **Not in the UI's own area** (the Tauri relay's function and event, the routes, the store
   keys): the files `relay`, `route`, `store`.
6. **The values are checked against the generated types.** The names come from `esir-api`,
   whose TypeScript and Kotlin types are generated (ADR-0040). In React every object is
   `satisfies` the generated type, so a name the core doesn't have fails to compile. A value
   that a generated enum already names is not typed again: the area's file re-exports it, so
   the usage is still one place.
7. **The same key in both languages**: `CASHIER_EVENT.changed` and `CashierEvent.CHANGED` stand
   for the same string, so a screen ported to Kotlin (ADR-0042) keeps its names.

**Not a fixed string** (these stay where they are):

| What | Where it goes |
|---|---|
| A text a person reads (a label, a message for an error code) | `i18next` / the Android string resources, never `constants` and never typed in a component |
| A style class, a test id | in the component |
| A number (a size, a limit, a timeout) | not covered by this rule |

## 2. State: one store per area, kept fresh by the core

Decided by the user, 2027-01-01: Zustand, no TanStack Query (as ADR-0040).

| The data is | Where it lives | Cleared |
|---|---|---|
| Small, shared or live (cart, cashiers, units, tax rates, PFR status) | The area's store: a Zustand store in React, one app-wide class with a `StateFlow` in Kotlin | By rule 5 only |
| A list that can be long (receipts, articles) | The screen's own state, page by page; searching it is a query to the core | When the screen closes |
| Of one screen only (an open dialog, typed text) | `useState` / the screen's `ViewModel` | With the screen |

1. **One store per area**, named as its `constants` file, the same in both languages.
2. **Only an answer or an event from the core changes the core's data in a store**, never a
   tap. No optimistic update.
3. **Reading and changing follow `ecrs-messages`** (sections 2 and 3): every screen asks when
   it opens, and a change stores the object the core returns. A store holds no time of last
   fetch.
   - **Waiting and the error of a command are written once**, in the `useCommand` hook; a
     component has no `setSaving` of its own.
4. **Data shown outside its own screen** (the cart, quick-select tiles, PFR status) is loaded
   at the app's start, and its event is handled whichever screen is open.
5. **A store is emptied and filled again in two cases**: the connection to the core was lost
   and events were missed (a new `session.snapshot`), and another cashier logged in or out
   (the next one may not be allowed to see the same data).
6. **The UI may filter and sort a small list for display** (active only, a typed search).
   What a person may not see is left out by the core, never hidden by the UI.

## 3. Done when

1. Search the changed files, outside `constants`, for a quoted string that looks like a name
   on the wire or a code: `grep -rnE "['\"][a-z]+\.[a-z_.]+['\"]|['\"][A-Z][A-Z0-9_]{3,}['\"]" src --include=*.ts --include=*.tsx`
   (in Kotlin: the same pattern over `*.kt`). Nothing outside `constants`, or each hit is a
   row of the "Not a fixed string" table.
2. Every file in `constants` is named as one area in the singular, and holds only constants.
3. React: `tsc --noEmit` is clean, so every value is one the generated types know.

4. No store is changed from a tap's handler except with the core's answer, and no store holds
   a time of fetching.

A check that fails is fixed, not noted. A check that can't run yet (no app, no generated
types) is reported as not run, with the reason.

## Why one place?

A command or an event name is a contract with the certified core. Typed in ten components,
one typing mistake is a button that silently does nothing, and a rename is a search through
the whole app. In one file per area, what the UI can say to the core about a user is read
in one screen, and the React and the Kotlin UI can be compared file by file.
