# US Treasury auction results

| | |
|---|---|
| **Where** | `https://www.treasurydirect.gov/TA_WS/securities/auctioned?format=json&days=7` |
| **Key needed** | No |
| **Released (New York time)** | The day of the auction |
| **Lag** | Same day |
| **Revised** | Not normally |
| **History** | Use the search endpoint for older auctions |
| **Reuse** | US government data |
| **Fallback** | Fiscal Data's `auctions_query`, for auctions before late October 2026 |
| **Last checked** | 2026-12-11 |

## Traps

- **The Fiscal Data copy has stopped.** `auctions_query` still answers with HTTP 200, but on 11 December 2026 it held nothing after the 22 October auction, and its last rows had no bid-to-cover ratio. A job that only checks the status code will not notice.
- **There is no `auctionDate` in the TreasuryDirect reply.** Use `competitiveAuctionCloseDate`.
- **Every number is a string**, and amounts are in dollars, not millions.

## Sources

- [TreasuryDirect auction results](https://www.treasurydirect.gov/auctions/announcements-data-results/)
- [Fiscal Data auctions dataset](https://fiscaldata.treasury.gov/datasets/treasury-securities-auctions-data/)
