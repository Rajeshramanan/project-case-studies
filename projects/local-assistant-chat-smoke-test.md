# Local AI assistant: Testing the first chat replies

**Tested:** December 20, 2026 · **Status:** Windows prototype; chat output issue reproduced, fix not yet verified.

## What I wanted to check

Could my laptop run a local model and show a usable reply in the assistant’s chat interface? I used Ollama and Qwen3 4B. This was a smoke test, not a speed benchmark.

## What I tested

I sent a short greeting, then a separate prompt asking the assistant to introduce itself. Both prompts produced visible output. In both cases, the chat displayed text about how the model planned to answer, where I expected a concise reply.

| Check | Observed result |
| --- | --- |
| Send a short greeting | The interface displayed generated text, including answer-planning text. |
| Ask the assistant to introduce itself | The same behavior appeared on a second prompt. |

My takeaway: **“the model responded” and “the chat showed the expected answer” are separate checks.** Getting output confirmed the first; it didn’t prove the second.

## What remains unverified

I haven’t confirmed whether the issue originates in the model settings, response handling, or the interface. A useful next test is to compare the local API response with what the chat displays for the same two prompts, then rerun both prompts after a change. This test does not establish performance, saved chat history, or that the assistant can control other apps.

[Back to the portfolio](../README.md)
