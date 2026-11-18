#######################################################################################################################
# Course: ENGR 1302
# Section: 011
# Project: 2 - Creative Programming
# Name: Joel Akanbi
# Date: 20261108
# Team:
# Submission Type: Individual
# Copyright: UNC Charlotte
# Description: Button 1 plays Twinkle Twinkle Little Star. Button 2 plays
# Jingle Bells (verse and chorus) as the proposed bonus song.
# Hardware playback of these songs has not yet been verified.
#######################################################################################################################

# Import needed libraries
from machine import Pin, PWM
from time import sleep

# Initialize hardware and peripherals
led_1 = Pin(10, Pin.OUT)
led_2 = Pin(11, Pin.OUT)
led_3 = Pin(12, Pin.OUT)
led_4 = Pin(13, Pin.OUT)
button_1 = Pin(14, Pin.IN, Pin.PULL_UP)
button_2 = Pin(15, Pin.IN, Pin.PULL_UP)
button_3 = Pin(16, Pin.IN, Pin.PULL_UP)
button_4 = Pin(17, Pin.IN, Pin.PULL_UP)

pwm0 = PWM(Pin(6), freq=440, duty_u16=0)

# Initialize variables
duty_ratio = 0.5
MAX_U16 = 2**16-1
integer_scaler = int(MAX_U16*duty_ratio)

# Frequencies in hertz for the notes used in these two songs.
frequencies = {
    "C4": 262, "D4": 294, "E4": 330, "F4": 349,
    "G4": 392, "A4": 440, "B4": 494,
    "C5": 523, "D5": 587, "E5": 659, "F5": 698,
    "G5": 784, "A5": 880
}


def play_note(pwm0, note, duration):
    # A rest is silent for its entire duration.
    if note == "REST":
        pwm0.duty_u16(0)
        sleep(duration)
    else:
        pwm0.freq(frequencies[note])
        pwm0.duty_u16(integer_scaler)
        sleep(duration * 0.9)
        pwm0.duty_u16(0)
        sleep(duration * 0.1)


def play_song_1(pwm0):
    print("Twinkle Twinkle Little Star")
    # Durations are in beats; 42 played notes.
    song = [
        ('C4', 1), ('C4', 1), ('G4', 1), ('G4', 1), ('A4', 1), ('A4', 1), ('G4', 2),
        ('F4', 1), ('F4', 1), ('E4', 1), ('E4', 1), ('D4', 1), ('D4', 1), ('C4', 2),
        ('G4', 1), ('G4', 1), ('F4', 1), ('F4', 1), ('E4', 1), ('E4', 1), ('D4', 2),
        ('G4', 1), ('G4', 1), ('F4', 1), ('F4', 1), ('E4', 1), ('E4', 1), ('D4', 2),
        ('C4', 1), ('C4', 1), ('G4', 1), ('G4', 1), ('A4', 1), ('A4', 1), ('G4', 2),
        ('F4', 1), ('F4', 1), ('E4', 1), ('E4', 1), ('D4', 1), ('D4', 1), ('C4', 2),
    ]
    seconds_per_beat = 0.4
    for note, beats in song:
        play_note(pwm0, note, beats * seconds_per_beat)
    pwm0.duty_u16(0)
    print("Completed playing Twinkle Twinkle Little Star.")


def play_song_2(pwm0):
    print("Jingle Bells")
    # Durations are in beats; 99 played notes.
    song = [
        ('E4', 1), ('C5', 1), ('B4', 1), ('A4', 1), ('G4', 3), ('E4', 0.5), ('E4', 0.5),
        ('E4', 1), ('C5', 1), ('B4', 1), ('A4', 1), ('G4', 4), ('F4', 1), ('D5', 1),
        ('C5', 1), ('B4', 1), ('A4', 4), ('G5', 1), ('G5', 1), ('F5', 1), ('D5', 1),
        ('E5', 4), ('E4', 1), ('C5', 1), ('B4', 1), ('A4', 1), ('G4', 3), ('E4', 0.5),
        ('E4', 0.5), ('E4', 1), ('C5', 1), ('B4', 1), ('A4', 1), ('G4', 4), ('F4', 1),
        ('D5', 1), ('C5', 1), ('B4', 1), ('G5', 1), ('G5', 1), ('G5', 1), ('G5', 1),
        ('A5', 1), ('G5', 1), ('F5', 1), ('D5', 1), ('C5', 2), ('G4', 2), ('E5', 1),
        ('E5', 1), ('E5', 2), ('E5', 1), ('E5', 1), ('E5', 2), ('E5', 1), ('G5', 1),
        ('C5', 1.5), ('D5', 0.5), ('E5', 4), ('F5', 1), ('F5', 1), ('F5', 1.5), ('F5', 0.5),
        ('F5', 1), ('E5', 1), ('E5', 1), ('E5', 0.5), ('E5', 0.5), ('E5', 1), ('D5', 1),
        ('D5', 1), ('E5', 1), ('D5', 2), ('G5', 2), ('E5', 1), ('E5', 1), ('E5', 2),
        ('E5', 1), ('E5', 1), ('E5', 2), ('E5', 1), ('G5', 1), ('C5', 1.5), ('D5', 0.5),
        ('E5', 4), ('F5', 1), ('F5', 1), ('F5', 1.5), ('F5', 0.5), ('F5', 1), ('E5', 1),
        ('E5', 1), ('E5', 0.5), ('E5', 0.5), ('G5', 1), ('G5', 1), ('F5', 1), ('D5', 1),
        ('C5', 4),
    ]
    seconds_per_beat = 0.3
    for note, beats in song:
        play_note(pwm0, note, beats * seconds_per_beat)
    pwm0.duty_u16(0)
    print("Completed playing Jingle Bells.")


# Teammates' songs are intentionally omitted from the individual submission.
def play_song_3(pwm0):
    print("No individual song assigned to button 3.")


def play_song_4(pwm0):
    print("No individual song assigned to button 4.")


# Infinite control loop to keep the programming running on the embedded controller forever
while True:
    # Turn LEDs off by default.
    led_1.value(0)
    led_2.value(0)
    led_3.value(0)
    led_4.value(0)

    # Check if a button has been pressed, turn on its LED, and play its song
    if(button_1.value() == 0):
        led_1.value(1)
        play_song_1(pwm0)
    elif(button_2.value() == 0):
        led_2.value(1)
        play_song_2(pwm0)
    elif(button_3.value() == 0):
        led_3.value(1)
        play_song_3(pwm0)
    elif(button_4.value() == 0):
        led_4.value(1)
        play_song_4(pwm0)
    else:
        print("Press a button to play a song.")

    sleep(1)
    
