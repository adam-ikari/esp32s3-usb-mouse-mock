# LED 管脚
# M5Stack StampS3 (ESP32-S3): onboard WS2812B is on GPIO21 = board.NEOPIXEL
# (original RP2040 build used board.GP16)
import board

LED_PIN = board.NEOPIXEL