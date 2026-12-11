# CNN Fear and Greed index

| | |
|---|---|
| **Where** | cnn.com/markets/fear-and-greed |
| **Key needed** | No public API |
| **Released (New York time)** | During the day |
| **Lag** | None |
| **Revised** | Not stated |
| **History** | Not offered as a download |
| **Reuse** | CNN's terms of use |
| **Fallback** | Build your own from the parts: VIX, credit spreads, breadth |
| **Last checked** | 2026-12-11 |

## Traps

- **The address many scripts use refuses them.** `production.dataviz.cnn.io` answers automated clients with HTTP 418. That is CNN saying no, so do not build on it.
- **It is made of things you can get directly**, and then you also know when each part was published.

## Sources

- [The index](https://www.cnn.com/markets/fear-and-greed)
