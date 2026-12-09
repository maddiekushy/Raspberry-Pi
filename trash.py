from gpiozero import Button
from gpiozero import OutputDevice
from RPLCD.i2c import CharLCD
from time import sleep

blue = Button()
yellow = Button()
purple = Button()
pink = Button()
black = Button()

lcd = CharLCD(i2c_expander='PCF8574', address=0x27, port=1, cols=16, rows=2)

lcd.write_string("Press:")
lcd.crlf()  
lcd.write_string("BLUE-plastic YELLOW-paper PURPLE-metal PINK-glass BLACK-other")

lcd.sleep(10)

if blue.is_pressed:
  plastic

elif yellow.is_pressed:
  paper

elif purple.is_pressed:
  metal

elif pink.is_pressed:
  glass

else:
  other

def plastic():
  lcd.write_string("PLASTIC: Press BLACK if it's soft, or PINK if it's hard")
  
  if black.is_pressed:
    lcd.write_string("TRASH")
  
  if pink.is_pressed:
    lcd.write_string("RECYCLE")

def paper():
  lcd.write_string("PAPER: Press BLACK if it's coated in plastic, or PINK if it's not")
  
  if black.is_pressed:
    lcd.write_string("TRASH")
  
  if pink.is_pressed:
    lcd.write_string("UNCOATED: Press BLUE if it has food on it, or YELLOW if not")
   
    if blue.is_pressed:
      lcd.write_string("COMPOST")

    if yellow.is_pressed:
      lcd.write_string("RECYCLE")

def metal():
  lcd.write_string("METAL: Press BLACK if it's foil, or PINK if it's a can/bottle")
  
  if black.is_pressed:
    lcd.write_string("TRASH")
  
  if pink.is_pressed:
    lcd.write_string("RECYCLE")

def plastic():
  lcd.write_string("GLASS: RECYCLE")

def other():
  lcd.write_string("OTHER: Press BLACK if it's food/organic, or PINK if it's not")
  
  if black.is_pressed:
    lcd.write_string("COMPOST")
  
  if pink.is_pressed:
    lcd.write_string("TRASH")


