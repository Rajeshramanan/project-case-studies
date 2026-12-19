# Android payment sound box: Testing what should trigger a spoken alert

**Status:** Android debug prototype · **Recorded build:** November 2026

## Problem

I wanted to prototype a phone-based sound box for shops: a spoken cue when a payment message arrives, without announcing debits, one-time codes or credits for an account the shopkeeper hasn't selected. A spoken cue is not proof that money settled.

## My contribution

I developed the Android prototype with coding-assistant support. I focused on separating the text-to-speech step from the choice of which messages should trigger it. The Kotlin prototype parses a message, checks whether it looks like a credit for a selected account, and prepares an amount phrase for Android text-to-speech. Keeping these steps separate made it possible to test the decision without depending on a live transfer.

## What the build report showed

The November development log recorded a successful debug build and a passing unit-test run. It also recorded an amount-to-words formatting failure that was corrected before the tests were rerun.

| Test case | Reported result |
| --- | --- |
| Credit for a selected account | Produced the expected announcement text |
| Debit, one-time code or credit for an unselected account | No announcement |
| The same payment message arriving again | No second announcement in the test |

## Limits

These are unit-test and build results, not an on-device demonstration of speech or background delivery. The prototype was not shown to verify settlement, authenticate a sender or work across real banks and devices. No messages, account data, APK or source code are included here.

[Back to the portfolio](../README.md)
