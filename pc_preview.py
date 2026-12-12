#Because your PC doesn't have a physical board.DISPLAY object
#like the Waveshare board does, you just use PyGameDisplay in
#your desktop test script to create the virtual screen—everything
#else (displayio.Group, TileGrid, and OnDiskBitmap) works identically
#to what will run on your ESP32.

import time #tracks time to be able to show animations at human speed
import displayio
from blinka_displayio_pygamedisplay import PyGameDisplay

# 1. Create a virtual 320x240 screen on your PC monitor
display = PyGameDisplay(width=320, height=240)


while display.running:
    
    