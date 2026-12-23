# Academic accounting prototype: Making ledger entries easier to review

**Milestone:** March 15, 2026 · **Status:** Prototype interface; no live posting verified.

## The problem

A general ledger label tells the reviewer where an entry belongs, but not necessarily which customer, supplier, or product it refers to. In my final-year accounting prototype, I wanted the review screen to show both without turning a party or product name into a ledger category.

## What I worked on

The March revision kept the ledger label and added a line below it for details when available. For example, using fictional data, the reviewer could see **Accounts Receivable** as the ledger and **Demo Customer A** below it. The screen also hid the upload form once an analysis result was available, so reviewers could focus on the proposed entries.

## Evidence and limits

The March 15 repository revisions show the optional details field, its display below the ledger name, and the upload form being hidden in the review state. They show what was implemented in the prototype, not whether every document was interpreted correctly. I’m not claiming that vouchers were imported into Tally, that balances reconciled, or that the prototype was used with real transactions.

## Related publication

R. Rajesh and R. Anitha, [AI-Based Automated Accounting and Receipt Verification System](https://doi.org/10.64388/IREV9I9-1715065), *Iconic Research and Engineering Journals*, 9(9), March 2026, pp. 1027–1030. The coauthored paper documents the larger receipt-verification and accounting-automation design; the prototype evidence above does not independently verify its performance claims.

[Back to the portfolio](../README.md)
