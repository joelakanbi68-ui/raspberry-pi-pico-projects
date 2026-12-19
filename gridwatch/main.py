"""GridWatch for Pico W / Pico 2 W. Save as main.py on the board."""
import sys
import select
import time
from machine import Pin

alarm = Pin(14, Pin.OUT, value=0)
red, green, blue = [Pin(n, Pin.OUT, value=0) for n in (2, 3, 4)]
buttons = [Pin(n, Pin.IN, Pin.PULL_UP) for n in (10, 11, 12, 13)]
capacity, demand = 1000, 400
sounds = []
deadline = time.ticks_ms()


def report():
    print("GW1", capacity, demand, int(blue.value()), int(red.value()), int(green.value()))


def apply(command):
    global capacity, demand, sounds, deadline
    old = capacity
    was_red, was_green = red.value(), green.value()
    if command == "+":
        demand = min(800, demand + 50)
    elif command == "-":
        demand = max(50, demand - 50)
    elif command == "F":
        capacity = 700
    elif command == "R":
        capacity = 1000
    elif command == "Z":
        capacity, demand = 1000, 400
    else:
        return

    # Reserve 200 MW for the hospital first.
    blue.on()
    left = capacity - 200
    red.value(left >= demand)
    if red.value():
        left -= demand
    green.value(left >= 350)
    report()

    pattern = []
    if capacity < old:
        pattern = [150, 120, 150, 120, 150]
    elif capacity > old:
        pattern = [500]
    elif was_red and not red.value():
        pattern = [200, 120, 200]
    elif was_green and not green.value():
        pattern = [200]
    if pattern or command == "Z":
        alarm.off()
        sounds = pattern
        deadline = time.ticks_ms()


def run():
    global deadline
    poll = select.poll()
    poll.register(sys.stdin, select.POLLIN)
    apply("Z")
    stable = [1] * 4
    raw = stable[:]
    changed = [time.ticks_ms()] * 4
    last = time.ticks_ms()
    while True:
        now = time.ticks_ms()
        for i, button in enumerate(buttons):
            value = button.value()
            if raw[i] != value:
                raw[i], changed[i] = value, now
            elif stable[i] != value and time.ticks_diff(now, changed[i]) >= 30:
                stable[i] = value
                if value == 0:
                    apply("+-FR"[i])
        if poll.poll(0):
            apply(sys.stdin.read(1))
        if time.ticks_diff(now, deadline) >= 0:
            if sounds:
                alarm.value(len(sounds) % 2)
                deadline = time.ticks_add(now, sounds.pop(0))
            else:
                alarm.off()
        if time.ticks_diff(now, last) >= 1000:
            report()
            last = now
        time.sleep_ms(5)


if __name__ == "__main__":
    try:
        run()
    finally:
        alarm.off()
