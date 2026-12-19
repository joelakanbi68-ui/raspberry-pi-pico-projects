# GridWatch

GridWatch simulates how a power grid responds when a generator fails. Download [index.html](index.html) and open it in a browser. The HTML, CSS and JavaScript run locally without any installation.

## Try a generator failure

1. Start with 1,000 MW of capacity and 950 MW of demand.
2. Select **Simulate generator failure**. Capacity falls to 700 MW. The hospital keeps 200 MW and homes keep 400 MW. The remaining 100 MW cannot supply the full 350 MW commercial load, so that district disconnects.
3. Reduce residential demand five times. At 150 MW, all three districts can run again. Check the event log for the reconnection.

The simulator considers each district in priority order and connects it only when its entire demand fits. The chart tracks power served and available capacity for the last minute.

## Connect a Pico over USB

1. Back up any existing main.py from the board. Upload [main.py](main.py) to the top level of the Pico's MicroPython filesystem. Disconnect MicroPico and reconnect the USB cable to start it.
2. Open [GridWatch](https://joelakanbi68-ui.github.io/raspberry-pi-pico-projects/gridwatch/) in desktop Chrome or Edge. Choose **Connect Pico** and select the board's USB serial port. Close other serial terminals if the port is busy.
3. Press button 3. The green LED should go out and the dashboard should show 600 MW served. Click **Restore generator** to bring it back. Disconnect to resume the browser simulation.

The Pico runs the simulation. Power values are simulated in both modes. The browser receives GPIO states once per second and after each command.

| Hardware | GPIO |
| --- | --- |
| Residential red, commercial green, hospital blue | GP2, GP3, GP4 with individual 1 kΩ series resistors |
| Increase, decrease, fail, restore | GP10–GP13 respectively, switches to ground |
| Active buzzer | GP14 via 1 kΩ to S8050 base, 10 kΩ base to ground |

The S8050 emitter goes to ground and the collector goes to buzzer negative. Connect buzzer positive to USB VBUS. The 1N4001 sits across the buzzer with its stripe toward positive.
