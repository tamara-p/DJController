from machine import Pin
import time

# Button on GPIO15, pulled up internally
button = Pin(8, Pin.IN, Pin.PULL_UP)

# LED on GPIO2
led = Pin(2, Pin.OUT)

while True:
    if button.value() == 0:   # pressed (active low)
        led.value(1)          # LED ON
    else:
        led.value(0)          # LED OFF
    time.sleep(0.01)
