# AURA: AI study-planning assistant prototype

**Milestone:** July 4, 2026  
**Status:** Local API prototype; integration test exposed an unresolved issue  
**Tools:** Python, FastAPI, browser-based API testing

## Problem

I wanted a study assistant that could help turn course information into a daily study plan, rather than requiring students to manually organize everything from a learning portal.

## My contribution

I defined the study-planning goal and worked on the local prototype with AI-assisted development. I tested the application against my own learning portal and inspected the API response after completing the browser sign-in myself.

## What I observed

| Check | Observed result |
| --- | --- |
| Manual browser sign-in | The learning dashboard was visible. |
| Local API session confirmation | The API returned HTTP 409 (Conflict). |
| Study-plan generation from verified course data | Not established by this test. |

The July 4 screenshots captured the dashboard and the API response. They demonstrated a mismatch between the browser state and the application's reported state. I investigated the session-checking logic and requested diagnostic logging before attempting a fix.

## What this taught me

Successful manual sign-in does not establish that an application has correctly recognized the session. Testing the real workflow exposed a problem that needed investigation rather than treating the integration as finished. A useful follow-up test would compare expected and actual application states using fictional course records, without retaining personal account information.

## Evidence and limits

This is a record of the observed prototype test, not a claim that automatic course retrieval, study-plan generation, or a corrected integration worked end to end. The project is separate from my local general-purpose AI chat assistant. I am keeping the source files, account details, and original screenshots private.
