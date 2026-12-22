import lgpio  # runs on all models, as does gpiozero
import time

CHIP = 0       # GPIO chip 0 on all Pi models
LED_PIN = 17   # BCM GPIO 17

h = lgpio.gpiochip_open(CHIP)
lgpio.gpio_claim_output(h, LED_PIN)

for _ in range(5):
    lgpio.gpio_write(h, LED_PIN, 1)  # LED on
    time.sleep(0.5)
    lgpio.gpio_write(h, LED_PIN, 0)  # LED off
    time.sleep(0.5)

lgpio.gpiochip_close(h)