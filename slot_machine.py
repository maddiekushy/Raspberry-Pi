import random
import time
from time import sleep
import tm1637
from gpiozero import LED
from gpiozero import Button
from gpiozero import OutputDevice

led = LED(12)
button1 = Button(4)
button2 = Button(22)
display = tm1637.TM1637(clk=18, dio=17)

button1.when_pressed = led.on
button1.when_released = led.off

# rig_display is a function that causes the player to win when a second, separate button is pressed. It generates a 4-digit number with all the same digits and shows the number on the dislpay.
def rig_display():
        digit = random.choice("123456789") # the function choses a number 1-9 then makes extends that number to 4 digits.
        same_digit_number = int(digit * 4) # i.e. 4 ---> 4444. I used this method rather than chosing from a list of the 10 possible winning numbers because it's more streamline.
        formatted_rig = (f"{same_digit_number}")
        print(f"Generated Number: {same_digit_number})
        display.show(same_digit_number)

# generate_and_display is a function that generates a random 4-digit number, showing that number on the display.
def generate_and_display():
        random_number = random.randint(0, 9999) # generates a number between 0 and 9999. If the number is not 4 digits, it is extended to 4 places.
        formatted_str = (f"{random_number:04d}") # i.e. 312 ---> 0312
        print(f"Generated Number: {formatted_str}")
        display.show(formatted_str)

button1.when_pressed = generate_and_display #Button one gives a random number
button2.when_pressed = rig_display #Button two gives a winning number

pause()
