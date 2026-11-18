# Raspberry Pi Pico Projects

I'm Joel Akanbi, an engineering student at UNC Charlotte. These projects use a Pico 2 W to read sensors and buttons, control LEDs, and generate musical notes.

## [Vehicle Door and Interior-Light Controller](vehicle-controller/)

I used a Raspberry Pi Pico to prototype two vehicle functions for ENGR 1302: a door-ajar indicator and interior lights. Push buttons represented vehicle inputs, and LEDs represented the controller outputs.

## [Button-Controlled Music Player](music-player/)

I programmed two buttons to select Twinkle Twinkle Little Star or Jingle Bells. The program lights the corresponding LED and changes the frequency of a pulse-width modulation (PWM) output for each note. I tested LED behavior during wiring. Full song playback on the hardware is still unverified.

## [Thermistor Temperature Sensor](thermistor/)

I used a thermistor and resistor to produce a voltage that changes with temperature. The Pico reads the voltage on GP27 and converts the reading to degrees Fahrenheit. I checked the response by warming the sensor with my finger.

## [Bridge Overload Warning](bridge-warning/)

I used a push button to simulate a bridge overload. The Pico reads the button and indicates the simulated overload with an LED and a console message.
