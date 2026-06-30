# Design: Port rpi-pico-usb-mouse to M5Stack StampS3 (ESP32-S3)

**Date:** 2026-06-30
**Goal:** 能用 — a working USB HID natural-mouse-movement simulator on the StampS3.

## Context

Source: https://github.com/adam-ikari/rpi-pico-usb-mouse — a CircuitPython 10.0.3 app for RP2040 that emulates human-like cursor motion as a USB HID mouse at 125 Hz, with six auto-switching movement modes, a vector PID controller, quadratic Bézier curves (fixed-point), Perlin-noise tremor, and a WS2812 status LED.

Target: M5Stack StampS3 (ESP32-S3FN8). CircuitPython 10.2.1 is available for board id `m5stack_stamp_s3`.

## Why this is barely a port

The source is CircuitPython; the StampS3 runs CircuitPython. All algorithm modules are pure Python and hardware-agnostic, so they carry over byte-for-byte. The only mandatory change is the LED pin.

## Hardware facts (verified from CircuitPython board def `m5stack_stamp_s3`)

- Onboard addressable LED: WS2812B-2020, single pixel, on **GPIO21** (`board.NEOPIXEL`). Original used RP2040 `board.GP16`.
- BOOT/user button: GPIO0 (`board.BUTTON` / `board.G0`).
- Native USB-OTG; enumerates a UF2 bootloader drive.

## Scope (minimal, "能用"-focused)

1. **Edit `pin_config.py`** — `board.GP16` → `board.NEOPIXEL`. The single logic change.
2. **Keep all other modules unchanged** — `boot.py`, `code.py`, `constants.py`, `application.py`, `mouse_mover.py`, `movement_modes.py`, `pid_controller.py`, `noise_generator.py`, `fast_math.py`, `fixed_point.py`, `random_generator.py`, `led_controller.py`, `performance_stats.py`.
3. **Copy `lib/`** — `adafruit_hid` (full package, used for `mouse.Mouse`) and `neopixel`.
4. **Replace `fw/`** — drop RP2040 UF2; point to StampS3 CP 10.2.1 UF2.
5. **Minimal `doc/`** — one short "how to flash to StampS3" page. Keep `DISCLAIMER.md`.

## Out of scope (deferred)

- Custom CircuitPython build / hard tamper-resistance (RP2040's "must reflash to modify" guarantee is inherently weaker on S3; accepted as soft-tamper).
- Tuning constants for S3 timing (only revisit if hardware smoke test shows problems).
- Formal verification docs.

## Flashing workflow (StampS3)

1. Download `adafruit-circuitpython-m5stack_stamp_s3-en_US-10.2.1.uf2`.
2. Hold **G0/BOOT**, connect USB, release → bootloader drive appears.
3. Drag UF2 → device reboots, mounts as `CIRCUITPY`.
4. Copy `lib/`, `code.py`, `boot.py`, and all `*.py` modules to `CIRCUITPY`.
5. Reset → device enumerates as HID mouse and begins moving.

## Success criteria

1. Device enumerates as a USB HID mouse and moves the cursor.
2. Onboard LED shows mode colors.
3. All files present and flashable on StampS3; one-line pin change is the only logic delta.
4. Hardware smoke test is run by the user (no physical board on my side); I deliver correct files + a clear procedure.

## Testing limitation

I cannot physically plug in a StampS3. I verify file correctness/consistency; the user runs the hardware smoke test. Each deliverable notes which is which.
