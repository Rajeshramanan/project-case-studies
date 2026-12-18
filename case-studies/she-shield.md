# She Shield: Testing the feedback on a safety bracelet prototype

**Status:** Team prototype · **Hardware tested:** ESP32-S3, Hall-effect sensor, vibration module

## My contribution

I worked on bench-testing the electronics for She Shield, a team project exploring a wearable safety alert. I focused on a piece we could test on its own: detecting a magnet and checking the vibration feedback.

## What I observed

| Check | Result recorded |
| --- | --- |
| Load a simple ESP32-S3 test | The LED blinked even though the serial monitor showed nothing. That separated a running program from the still-unresolved serial output. |
| Test the magnet sensor and vibration module together | During an early test, the motor kept running even with the magnet near the sensor. After troubleshooting the sensor and motor as a pair, I recorded that this bench step was done and moved on to the button logic. |

## What this does not show

The bench work does not establish that the full alert flow works. The panic-button timing logic was the next integration step; emergency notification delivery and reliability in real use were not verified by these tests. This is an engineering prototype, not a safety guarantee.

[Back to the portfolio](../README.md)
