# Raspberry-Pi
These python functions are exercises I created and stored on a Raspberry Pi 4. They use technical elements on a breadboard like LEDs, buttons, and displays

# About Trash.py
trash.py tells the user how they should dispose of their trash depending on the material. The user answers questions by pressing 5 different buttons. It is based on slot_machine.py, which prompts the user to press a button to receive a 4-digit number on a display. If the user generates a number with 4 of the same digits, they "win". However, there is a second button that, when pressed, automatically generates a number with 4 same digits. 

This program attemts to solve the problem of people disposing of their waste in the wrong place. When a piece of trash is placed in recycling or compost, it becomes far more difficult to sort and many times causes the recycling or compost to all be put in the landfill.

To make this project, you will need:
- 5 4-pin buttons
- 1 36-character i2c display
- 4 MF wires
- 10 MM wires
- Raspberry-Pi 4
- Breadboard
- Colored stickers (optional)

To wire the breadboard:
- align each of the 5 buttons accross the center gab of the board
- on opposing corners, wire one corner of each button to an individual GPIO (look to the code for referece), then wire the other corner to the the blue power rail
- connect the power rail to ground using the bottom of the rail
- connect the display's VCC to 5V, GND to ground, SDA to SDA, and SCL to SCL.
- try this starter code to ensure that the display is working:
```
    from RPLCD.i2c import CharLCD
   Update 0x27 to 0x3f if i2cdetect showed 3f
   lcd = CharLCD(i2c_expander='PCF8574', address=0x27, port=1, cols=16, rows=2)

   lcd.clear()
   lcd.write_string('Hello, Pi 4!')
   lcd.cursor_pos = (1, 0)
   lcd.write_string('Display works!')
```
Once you've confirmed your circuit is functioning, run your code in your Pi! 

*tips for troubleshooting:
- If your buttons don't appear to be working but you don't get an error message, try changing up your buttons and breadboard.
- make sure the GPIO pins in your code align with where your buttons are wired
