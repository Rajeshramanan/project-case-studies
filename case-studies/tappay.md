# Tappay: Getting the first card scan into software

**Status:** Bench prototype · **Stack tested:** Arduino, MFRC522 RFID reader, USB serial, Node.js

## What I was building

Tappay is a bus-fare prototype. Before working on fare rules, I wanted to answer a smaller question: could the reader pick up a physical card and get its identifier into software?

## The bench test

I connected the RFID reader to an Arduino and worked on passing card scans over USB serial to a local Node.js service. On one run the service started but Windows denied access to the serial port. That was a useful distinction: the server starting did not mean it could read the hardware.

The milestone was seeing the physical card's identifier show up. I treated the displayed identifier, not the server startup message, as the check that a scan made it through.

| Check | Result recorded |
| --- | --- |
| Start the local Node.js service | The service started; an early run reported a serial-port access error. |
| Tap a physical card | The card identifier appeared in the bench test. |

## What this does not show

This was a card-reading milestone, not a live fare system. Mobile tapping, destination-based fare deduction and payment processing were outside this test. No real money was needed. This write-up excludes card identifiers, raw logs and source code.

[Back to the portfolio](../README.md)
