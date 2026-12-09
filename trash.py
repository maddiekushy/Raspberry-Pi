from gpiozero import Button
from RPLCD.i2c import CharLCD
from time import sleep

blue = Button(4)
yellow = Button(17)
purple = Button(27)
pink = Button(22)
black = Button(5)

lcd = CharLCD(i2c_expander='PCF8574', address=0x27, port=1, cols=16, rows=2)

def display(line1, line2=""):
    lcd.clear()
    lcd.write_string(line1[:16])
    if line2:
        lcd.crlf()
        lcd.write_string(line2[:16])

def wait_for_choice(btn1, btn2):
    while True:
        if btn1.is_pressed:
            sleep(0.2) 
            return 1
        if btn2.is_pressed:
            sleep(0.2)
            return 2
        sleep(0.05)

def plastic():
    display("PLASTIC:", "BLK:Soft PNK:Hard")
    choice = wait_for_choice(black, pink)
    if choice == 1:
        display("TRASH")
    else:
        display("RECYCLE")

def paper():
    display("PAPER: plastic coated?", "BLK:Yes  PNK:No")
    choice = wait_for_choice(black, pink)
    if choice == 1:
        display("TRASH")
    else:
        display("Has food on it?", "BLU:Yes  YEL:No")
        choice2 = wait_for_choice(blue, yellow)
        if choice2 == 1:
            display("COMPOST")
        else:
            display("RECYCLE")

def metal():
    display("METAL:", "BLK:Foil PNK:Can")
    choice = wait_for_choice(black, pink)
    if choice == 1:
        display("TRASH")
    else:
        display("RECYCLE")

def glass():
    display("GLASS:", "RECYCLE")

def other():
    display("Food/Organic?", "BLK:Yes  PNK:No")
    choice = wait_for_choice(black, pink)
    if choice == 1:
        display("COMPOST")
    else:
        display("TRASH")

while True:
    display("BLU:Plas YEL:Pap", "PUR:Met PNK:Gls")
    
    while True:
        if blue.is_pressed:
            sleep(0.2)
            plastic()
            break
        elif yellow.is_pressed:
            sleep(0.2)
            paper()
            break
        elif purple.is_pressed:
            sleep(0.2)
            metal()
            break
        elif pink.is_pressed:
            sleep(0.2)
            glass()
            break
        elif black.is_pressed:
            sleep(0.2)
            other()
            break
        sleep(0.05)
        
    sleep(4)  

