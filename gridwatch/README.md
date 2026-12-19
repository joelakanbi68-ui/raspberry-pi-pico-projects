# GridWatch

GridWatch simulates how a power grid responds when a generator fails. Download [index.html](index.html) and open it in a browser. The HTML, CSS and JavaScript run locally without any installation.

## Try a generator failure

1. Start with 1,000 MW of capacity and 950 MW of demand.
2. Select **Simulate generator failure**. Capacity falls to 700 MW. The hospital keeps 200 MW and homes keep 400 MW. The remaining 100 MW cannot supply the full 350 MW commercial load, so that district disconnects.
3. Reduce residential demand five times. At 150 MW, all three districts can run again. Check the event log for the reconnection.

The simulator considers each district in priority order and connects it only when its entire demand fits. The chart tracks power served and available capacity for the last minute.

## Hardware plans

This version uses simulated data. A future Raspberry Pi Pico 2 W interface could map the controls to push buttons and show district status with three LEDs.
