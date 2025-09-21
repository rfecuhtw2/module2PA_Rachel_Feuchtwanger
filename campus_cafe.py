Python 3.13.7 (tags/v3.13.7:bcee1c3, Aug 14 2025, 14:15:11) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
def campus_cafe():
    print("Campus Cafe")
    print("Coffee - $2.25")
    print("Muffin - $2.75")

    
def campus_cafe():
    print("Campus Cafe")
    print("Coffee - $2.25")
    print("Muffin - $2.75")
    question = "How many coffees?"
    coffee = int(input(question))

    
campus_cafe()
Campus Cafe
Coffee - $2.25
Muffin - $2.75
How many coffees?
Traceback (most recent call last):
  File "<pyshell#9>", line 1, in <module>
    campus_cafe()
  File "<pyshell#8>", line 6, in campus_cafe
    coffee = int(input(question))
ValueError: invalid literal for int() with base 10: ''
def campus_cafe():
    print("Campus Cafe")
    #printing part of the menu#
    print("Coffee - $2.25")
    #telling user the coffee price#
    print("Muffin - $2.75")
    #telling user the muffin price#
    question = "How many coffees?"
    coffees = int(input(question))
    #getting user input of how many coffees they want#
    question_2 = "how many muffins?"
    muffins = int(input(question_2))
    #getting user input for how many muffins the want#
    coffee_price = coffees * 2.25
    #calculate coffe price#
    muffin_price = muffins * 2.75
    #calculate muffin price#
    question_3 = "Enter tip percent"
    #asking for tip amount#
    tip_percent = int(input(queston_3))
    #getting tip amount from user#
    subtotal = coffe_price + muffin_price
    tip = subtotal * (tip_percent/100)
    #calcualting the tip#
    tax = subtotal * 0.08875
    total = subtotal + tip + tax
    print (total)

    

campus_cafe()
Campus Cafe
Coffee - $2.25
Muffin - $2.75
How many coffees?2
how many muffins?2
Traceback (most recent call last):
  File "<pyshell#23>", line 1, in <module>
    campus_cafe()
  File "<pyshell#21>", line 20, in campus_cafe
    tip_percent = int(input(queston_3))
NameError: name 'queston_3' is not defined. Did you mean: 'question_3'?
NameError: name 'queston_3' is not defined. Did you mean: 'question_3'?
SyntaxError: invalid syntax

def campus_cafe():
    print("Campus Cafe")
    #printing part of the menu#
    print("Coffee - $2.25")
    #telling user the coffee price#
    print("Muffin - $2.75")
    #telling user the muffin price#
    question = "How many coffees?"
    coffees = int(input(question))
    #getting user input of how many coffees they want#
    question_2 = "how many muffins?"
    muffins = int(input(question_2))
    #getting user input for how many muffins the want#
    question_3 = "Enter tip percent"
    #asking for tip amount#
    tip_percent = int(input(queston_3)
    #getting tip amount from user#
    coffee_price = coffees * 2.25
    #calculate coffe price#
    muffin_price = muffins * 2.75
    #calculate muffin price#
    subtotal = coffe_price + muffin_price
    tip = subtotal * (tip_percent/100)
    #calcualting the tip#
    tax = subtotal * 0.08875
    total = subtotal + tip + tax
    print (total)
                      
SyntaxError: '(' was never closed

def campus_cafe():
    print("Campus Cafe")
    #printing part of the menu#
    print("Coffee - $2.25")
    #telling user the coffee price#
    print("Muffin - $2.75")
    #telling user the muffin price#
    question = "How many coffees?"
    coffees = int(input(question))
    #getting user input of how many coffees they want#
    question_2 = "how many muffins?"
    muffins = int(input(question_2))
    #getting user input for how many muffins the want#
    question_3 = "Enter tip percent"
    #asking for tip amount#
    tip_percent = int(input(question_3))
    #getting tip amount from user#
    coffee_price = coffees * 2.25
    #calculate coffe price#
    muffin_price = muffins * 2.75
    #calculate muffin price#
    subtotal = coffe_price + muffin_price
    tip = subtotal * (tip_percent/100)
    #calcualting the tip#
    tax = subtotal * 0.08875
    total = subtotal + tip + tax
    print (total)

    
campus_cafe()
Campus Cafe
Coffee - $2.25
Muffin - $2.75
How many coffees?2
how many muffins?2
Enter tip percent5
Traceback (most recent call last):
  File "<pyshell#30>", line 1, in <module>
    campus_cafe()
  File "<pyshell#29>", line 22, in campus_cafe
    subtotal = coffe_price + muffin_price
NameError: name 'coffe_price' is not defined. Did you mean: 'coffee_price'?
def campus_cafe():
    print("Campus Cafe")
    #printing part of the menu#
    print("Coffee - $2.25")
    #telling user the coffee price#
    print("Muffin - $2.75")
    #telling user the muffin price#
    question = "How many coffees?"
    coffees = int(input(question))
    #getting user input of how many coffees they want#
    question_2 = "how many muffins?"
    muffins = int(input(question_2))
    #getting user input for how many muffins the want#
    question_3 = "Enter tip percent"
    #asking for tip amount#
    tip_percent = int(input(queston_3)
    #getting tip amount from user#
    coffee_price = coffees * 2.25
    #calculate coffe price#
    muffin_price = muffins * 2.75
    #calculate muffin price#
    subtotal = coffee_price + muffin_price
    tip = subtotal * (tip_percent/100)
    #calcualting the tip#
    tax = subtotal * 0.08875
    total = subtotal + tip + tax
    print (total)
                      
SyntaxError: '(' was never closed

def campus_cafe():
    print("Campus Cafe")
    #printing part of the menu#
    print("Coffee - $2.25")
    #telling user the coffee price#
    print("Muffin - $2.75")
    #telling user the muffin price#
    question = "How many coffees?"
    coffees = int(input(question))
    #getting user input of how many coffees they want#
    question_2 = "how many muffins?"
    muffins = int(input(question_2))
    #getting user input for how many muffins the want#
    question_3 = "Enter tip percent"
    #asking for tip amount#
    tip_percent = int(input(queston_3))
    #getting tip amount from user#
    coffee_price = coffees * 2.25
    #calculate coffe price#
    muffin_price = muffins * 2.75
    #calculate muffin price#
    subtotal = coffee_price + muffin_price
    tip = subtotal * (tip_percent/100)
    #calcualting the tip#
    tax = subtotal * 0.08875
    total = subtotal + tip + tax
    print (total)

    
campus_cafe()
Campus Cafe
Coffee - $2.25
Muffin - $2.75
How many coffees?2
how many muffins?2
Traceback (most recent call last):
  File "<pyshell#35>", line 1, in <module>
    campus_cafe()
  File "<pyshell#34>", line 16, in campus_cafe
    tip_percent = int(input(queston_3))
NameError: name 'queston_3' is not defined. Did you mean: 'question_3'?
NameError: name 'queston_3' is not defined. Did you mean: 'question_3'?
SyntaxError: invalid syntax
def campus_cafe():
    print("Campus Cafe")
    #printing part of the menu#
    print("Coffee - $2.25")
    #telling user the coffee price#
    print("Muffin - $2.75")
    #telling user the muffin price#
    question = "How many coffees?"
    coffees = int(input(question))
    #getting user input of how many coffees they want#
    question_2 = "how many muffins?"
    muffins = int(input(question_2))
    #getting user input for how many muffins the want#
    question_3 = "Enter tip percent"
    #asking for tip amount#
    tip_percent = int(input(question_3))
    #getting tip amount from user#
    coffee_price = coffees * 2.25
    #calculate coffe price#
    muffin_price = muffins * 2.75
    #calculate muffin price#
    subtotal = coffee_price + muffin_price
    tip = subtotal * (tip_percent/100)
    #calcualting the tip#
    tax = subtotal * 0.08875
    total = subtotal + tip + tax
    print (total)

    
campus_cafe()
Campus Cafe
Coffee - $2.25
Muffin - $2.75
How many coffees?2
how many muffins?2
Enter tip percent5
11.3875

def campus_cafe():
    print("Campus Cafe")
    #printing part of the menu#
    print("Coffee - $2.25")
    #telling user the coffee price#
    print("Muffin - $2.75")
    #telling user the muffin price#
    item_one = "Coffee"
    item_two = "Muffin"
    question = "How many coffees?"
    coffees = int(input(question))
    #getting user input of how many coffees they want#
    question_2 = "how many muffins?"
    muffins = int(input(question_2))
    #getting user input for how many muffins the want#
    question_3 = "Enter tip percent"
    #asking for tip amount#
    tip_percent = int(input(question_3))
    #getting tip amount from user#
    coffee_price = coffees * 2.25
    #calculate coffe price#
    muffin_price = muffins * 2.75
    #calculate muffin price#
    subtotal = coffee_price + muffin_price
    tip = subtotal * (tip_percent/100)
    #calcualting the tip#
    tax = subtotal * 0.08875
    total = subtotal + tip + tax
    print (f"coffees {x} item_one {@} {$2.25} {=} coffee_price")
    
SyntaxError: f-string: expecting a valid expression after '{'
def campus_cafe():
    print("Campus Cafe")
    #printing part of the menu#
    print("Coffee - $2.25")
    #telling user the coffee price#
    print("Muffin - $2.75")
    #telling user the muffin price#
    item_one = "Coffee"
    item_two = "Muffin"
    question = "How many coffees?"
    coffees = int(input(question))
    #getting user input of how many coffees they want#
    question_2 = "how many muffins?"
    muffins = int(input(question_2))
    #getting user input for how many muffins the want#
    question_3 = "Enter tip percent"
    #asking for tip amount#
    tip_percent = int(input(question_3))
    #getting tip amount from user#
    coffee_price = coffees * 2.25
    #calculate coffe price#
    muffin_price = muffins * 2.75
    #calculate muffin price#
    subtotal = coffee_price + muffin_price
    tip = subtotal * (tip_percent/100)
    #calcualting the tip#
    tax = subtotal * 0.08875
    total = subtotal + tip + tax
    print(coffees, "x", item_one, "@", "$2.25", "=", coffe_price")
          
SyntaxError: unterminated string literal (detected at line 29)
def campus_cafe():
    print("Campus Cafe")
    #printing part of the menu#
    print("Coffee - $2.25")
    #telling user the coffee price#
    print("Muffin - $2.75")
    #telling user the muffin price#
    item_one = "Coffee"
    item_two = "Muffin"
    question = "How many coffees?"
    coffees = int(input(question))
    #getting user input of how many coffees they want#
    question_2 = "how many muffins?"
    muffins = int(input(question_2))
    #getting user input for how many muffins the want#
    question_3 = "Enter tip percent"
    #asking for tip amount#
    tip_percent = int(input(question_3))
    #getting tip amount from user#
    coffee_price = coffees * 2.25
    #calculate coffe price#
    muffin_price = muffins * 2.75
    #calculate muffin price#
    subtotal = coffee_price + muffin_price
    tip = subtotal * (tip_percent/100)
    #calcualting the tip#
    tax = subtotal * 0.08875
    total = subtotal + tip + tax
    print(coffees, "x", item_one, "@", "$2.25", "=", coffee_price)
    print(muffins, "x", item_two, "@", "$2.75", "=", muffin_price)
    print(subtotal, ":")
    print (tax, ":")
    print(tip, ":")
    print(total, ":")
    print ("Thank you :)")

    
campus_cafe()
Campus Cafe
Coffee - $2.25
Muffin - $2.75
How many coffees?2
how many muffins?2
Enter tip percent10
2 x Coffee @ $2.25 = 4.5
2 x Muffin @ $2.75 = 5.5
10.0 :
0.8875 :
1.0 :
11.8875 :
Thank you :)
def campus_cafe():
    print("Campus Cafe")
    #printing part of the menu#
    print("Coffee - $2.25")
    #telling user the coffee price#
    print("Muffin - $2.75")
    #telling user the muffin price#
    item_one = "Coffee"
    item_two = "Muffin"
    question = "How many coffees?"
    coffees = int(input(question))
    #getting user input of how many coffees they want#
    question_2 = "how many muffins?"
    muffins = int(input(question_2))
    #getting user input for how many muffins the want#
    question_3 = "Enter tip percent"
    #asking for tip amount#
    tip_percent = int(input(question_3))
    #getting tip amount from user#
    coffee_price = coffees * 2.25
    #calculate coffe price#
    muffin_price = muffins * 2.75
    #calculate muffin price#
    subtotal = coffee_price + muffin_price
    tip = subtotal * (tip_percent/100)
    #calcualting the tip#
    tax_amount = 8.875
    tax = subtotal * (tax_amount/100)
    total = subtotal + tip + tax
    print(coffees, "x", item_one, "@", "$2.25", "=", coffee_price)
    print(muffins, "x", item_two, "@", "$2.75", "=", muffin_price)
    print(subtotal, ":")
    print (tax_amount, "%", ":")
    print(tip_percent, "%", ":")
    print(total, ":")
    print ("Thank you :)!")

    

campus_cafe()
Campus Cafe
Coffee - $2.25
Muffin - $2.75
How many coffees?2
how many muffins?2
Enter tip percent10
2 x Coffee @ $2.25 = 4.5
2 x Muffin @ $2.75 = 5.5
10.0 :
8.875 % :
10 % :
11.8875 :
Thank you :)!
def campus_cafe():
    print("Campus Cafe")
    #printing part of the menu#
    print("Coffee - $2.25")
    #telling user the coffee price#
    print("Muffin - $2.75")
    #telling user the muffin price#
    item_one = "Coffee"
    item_two = "Muffin"
    question = "How many coffees?"
    coffees = int(input(question))
    #getting user input of how many coffees they want#
    question_2 = "how many muffins?"
    muffins = int(input(question_2))
    #getting user input for how many muffins the want#
    question_3 = "Enter tip percent"
    #asking for tip amount#
    tip_percent = int(input(question_3))
    #getting tip amount from user#
    coffee_price = coffees * 2.25
    #calculate coffe price#
    muffin_price = muffins * 2.75
    #calculate muffin price#
    subtotal = coffee_price + muffin_price
    tip = subtotal * (tip_percent/100)
    #calcualting the tip#
    tax_amount = 8.875
    tax = subtotal * (tax_amount/100)
    total = subtotal + tip + tax
    print(coffees, "x", item_one, "@", "$2.25", "=", coffee_price)
    print(muffins, "x", item_two, "@", "$2.75", "=", muffin_price)
    print("Subtotal", ":", subtotal)
    print ("Tip","(", tip_percent, "%", ")", ":")
    print("Tax", "(", tax_amount "%", ")", ":", tax)
    print("Total", ":", total)
    print ("Thank you :)!")
    
SyntaxError: invalid syntax

def campus_cafe():
    print("Campus Cafe")
    #printing part of the menu#
    print("Coffee - $2.25")
    #telling user the coffee price#
    print("Muffin - $2.75")
    #telling user the muffin price#
    item_one = "Coffee"
    item_two = "Muffin"
    question = "How many coffees?"
    coffees = int(input(question))
    #getting user input of how many coffees they want#
    question_2 = "how many muffins?"
    muffins = int(input(question_2))
    #getting user input for how many muffins the want#
    question_3 = "Enter tip percent"
    #asking for tip amount#
    tip_percent = int(input(question_3))
    #getting tip amount from user#
    coffee_price = coffees * 2.25
    #calculate coffe price#
    muffin_price = muffins * 2.75
    #calculate muffin price#
    subtotal = coffee_price + muffin_price
    tip = subtotal * (tip_percent/100)
    #calcualting the tip#
    tax_amount = 8.875
    tax = subtotal * (tax_amount/100)
    total = subtotal + tip + tax
    print(coffees, "x", item_one, "@", "$2.25", "=", coffee_price)
    print(muffins, "x", item_two, "@", "$2.75", "=", muffin_price)
    print("Subtotal", ":", subtotal)
    print ("Tip","(", tip_percent, "%", ")", ":")
    print("Tax", "(", tax_amount, "%", ")", ":", tax)
    print("Total", ":", total)
    print ("Thank you :)!")

    
campus_cafe()
Campus Cafe
Coffee - $2.25
Muffin - $2.75
How many coffees?3
how many muffins?3
Enter tip percent10
3 x Coffee @ $2.25 = 6.75
3 x Muffin @ $2.75 = 8.25
Subtotal : 15.0
Tip ( 10 % ) :
Tax ( 8.875 % ) : 1.3312499999999998
Total : 17.83125
Thank you :)!
Thank you :)!
SyntaxError: unmatched ')'

def campus_cafe():
    print("Campus Cafe")
    #printing part of the menu#
    print("Coffee - $2.25")
    #telling user the coffee price#
    print("Muffin - $2.75")
    #telling user the muffin price#
    item_one = "Coffee"
    item_two = "Muffin"
    question = "How many coffees?"
    coffees = int(input(question))
    #getting user input of how many coffees they want#
    question_2 = "how many muffins?"
    muffins = int(input(question_2))
    #getting user input for how many muffins the want#
    question_3 = "Enter tip percent"
    #asking for tip amount#
    tip_percent = int(input(question_3))
    #getting tip amount from user#
    coffee_price = coffees * 2.25
    #calculate coffe price#
    muffin_price = muffins * 2.75
    #calculate muffin price#
    subtotal = coffee_price + muffin_price
    tip = subtotal * (tip_percent/100)
    #calcualting the tip#
    tax_amount = 8.875
    tax = subtotal * (tax_amount/100)
    total = subtotal + tip + tax
    print(coffees, "x", item_one, "@", "$2.25", "=", coffee_price)
    print(muffins, "x", item_two, "@", "$2.75", "=", muffin_price)
    print("Subtotal", ":", subtotal)
    print ("Tip","(", tip_percent, "%", ")", ":", tip)
    print("Tax", "(", tax_amount, "%", ")", ":", tax)
    print("Total", ":", total)
    print ("Thank you :)!")

    
campus_cafe()
Campus Cafe
Coffee - $2.25
Muffin - $2.75
How many coffees?3
how many muffins?3
Enter tip percent10
3 x Coffee @ $2.25 = 6.75
3 x Muffin @ $2.75 = 8.25
Subtotal : 15.0
Tip ( 10 % ) : 1.5
Tax ( 8.875 % ) : 1.3312499999999998
Total : 17.83125
Thank you :)!

def campus_cafe():
    print("---Campus Cafe---")
    #printing part of the menu#
    print("Coffee - $2.25")
    #telling user the coffee price#
    print("Muffin - $2.75")
    #telling user the muffin price#
    item_one = "Coffee"
    item_two = "Muffin"

    question = "How many coffees?"
    coffees = int(input(question))
    #getting user input of how many coffees they want#

    question_2 = "how many muffins?"
    muffins = int(input(question_2))
    #getting user input for how many muffins the want#

    question_3 = "Enter tip percent"
    #asking for tip amount#
    tip_percent = int(input(question_3))
    #getting tip amount from user#
    coffee_price = coffees * 2.25
    #calculate coffe price#
    muffin_price = muffins * 2.75
    #calculate muffin price#
    subtotal = coffee_price + muffin_price
    tip = subtotal * (tip_percent/100)
    #calcualting the tip#
    tax_amount = 8.875
    tax = subtotal * (tax_amount/100)
    total = subtotal + tip + tax

    print("---Receipt---")
    print(coffees,"x",item_one,"@","$2.25", "=", coffee_price)
    print(muffins,"x",item_two,"@","$2.75","=", muffin_price)
    print("Subtotal",":",   subtotal)
    print ("Tip","(", tip_percent, "%", ")",":",    tip)
    print("Tax","(",tax_amount,"%",")",":",    tax)
    print("Total",":",     total)
    print ("Thank you :)!")

    
campus_cafe()
---Campus Cafe---
Coffee - $2.25
Muffin - $2.75
How many coffees?3
how many muffins?3
Enter tip percent10
---Receipt---
3 x Coffee @ $2.25 = 6.75
3 x Muffin @ $2.75 = 8.25
Subtotal : 15.0
Tip ( 10 % ) : 1.5
Tax ( 8.875 % ) : 1.3312499999999998
Total : 17.83125
Thank you :)!
def campus_cafe():
    print("---Campus Cafe---")
    #printing part of the menu#
    print("Coffee - $2.25")
    #telling user the coffee price#
    print("Muffin - $2.75")
    #telling user the muffin price#
    item_one = "Coffee"
    item_two = "Muffin"

    question = "How many coffees?"
    coffees = int(input(question))
    #getting user input of how many coffees they want#

    question_2 = "how many muffins?"
    muffins = int(input(question_2))
    #getting user input for how many muffins the want#

    question_3 = "Enter tip percent"
    #asking for tip amount#
    tip_percent = int(input(question_3))
    #getting tip amount from user#
    coffee_price = coffees * 2.25
    #calculate coffe price#
    muffin_price = muffins * 2.75
    #calculate muffin price#
    subtotal = coffee_price + muffin_price
    tip = subtotal * (tip_percent/100)
    #calcualting the tip#
    tax_amount = 8.875
    tax = subtotal * (tax_amount/100)
    total = subtotal + tip + tax

    print("---Receipt---")
    print(coffees,"x",item_one,"@ $2.25 =", "$"coffee_price)
    print(muffins,"x",item_two,"@ $2.75 =", "$"muffin_price)
    print("Subtotal:",   subtotal)
    print ("Tip(", tip_percent,"):",    "$",round(tip,2))
    print("Tax(",tax_amount,"%):",    "$",round(tax,2))
    print("Total",":",     "$",total)
    print ("Thank you :)!")
    
SyntaxError: invalid syntax. Perhaps you forgot a comma?

def campus_cafe():
    print("---Campus Cafe---")
    #printing part of the menu#
    print("Coffee - $2.25")
    #telling user the coffee price#
    print("Muffin - $2.75")
    #telling user the muffin price#
    item_one = "Coffee"
    item_two = "Muffin"

    question = "How many coffees?"
    coffees = int(input(question))
    #getting user input of how many coffees they want#

    question_2 = "how many muffins?"
    muffins = int(input(question_2))
    #getting user input for how many muffins the want#

    question_3 = "Enter tip percent"
    #asking for tip amount#
    tip_percent = int(input(question_3))
    #getting tip amount from user#
    coffee_price = coffees * 2.25
    #calculate coffe price#
    muffin_price = muffins * 2.75
    #calculate muffin price#
    subtotal = coffee_price + muffin_price
    tip = subtotal * (tip_percent/100)
    #calcualting the tip#
    tax_amount = 8.875
    tax = subtotal * (tax_amount/100)
    total = subtotal + tip + tax

    print("---Receipt---")
    print(coffees,"x",item_one,"@ $2.25 =", "$",coffee_price)
    print(muffins,"x",item_two,"@ $2.75 =", "$",muffin_price)
    print("Subtotal:",   subtotal)
    print ("Tip(", tip_percent,"):",    "$",round(tip,2))
    print("Tax(",tax_amount,"%):",    "$",round(tax,2))
    print("Total",":",     "$",total)
    print ("Thank you :)!")

    
campus_cafe()
---Campus Cafe---
Coffee - $2.25
Muffin - $2.75
How many coffees?3
how many muffins?3
Enter tip percent10
---Receipt---
3 x Coffee @ $2.25 = $ 6.75
3 x Muffin @ $2.75 = $ 8.25
Subtotal: 15.0
Tip( 10 ): $ 1.5
Tax( 8.875 %): $ 1.33
Total : $ 17.83125
Thank you :)!
def campus_cafe():
    print("---Campus Cafe---")
    #printing part of the menu#
    print("Coffee - $2.25")
    #telling user the coffee price#
    print("Muffin - $2.75")
    #telling user the muffin price#
    item_one = "Coffee"
    item_two = "Muffin"

    question = "How many coffees?"
    coffees = int(input(question))
    #getting user input of how many coffees they want#

    question_2 = "how many muffins?"
    muffins = int(input(question_2))
    #getting user input for how many muffins the want#

    question_3 = "Enter tip percent"
    #asking for tip amount#
    tip_percent = int(input(question_3))
    #getting tip amount from user#
    coffee_price = coffees * 2.25
    #calculate coffe price#
    muffin_price = muffins * 2.75
    #calculate muffin price#
    subtotal = coffee_price + muffin_price
    tip = subtotal * (tip_percent/100)
    #calcualting the tip#
    tax_amount = 8.875
    tax = subtotal * (tax_amount/100)
    total = subtotal + tip + tax

    print("---Receipt---")
    print(coffees,"x",item_one,"@ $2.25 =", "$",coffee_price)
    print(muffins,"x",item_two,"@ $2.75 =", "$",muffin_price)
    print("Subtotal:",   subtotal)
    print ("Tip(", tip_percent,"):",    "$",round(tip,2))
    print("Tax(",tax_amount,"%):",    "$",round(tax,2))
    print("Total",":",     "$",round(total,2))
    print ("Thank you :)!")

campus_cafe()
---Campus Cafe---
Coffee - $2.25
Muffin - $2.75
How many coffees?3
how many muffins?3
Enter tip percent10
---Receipt---
3 x Coffee @ $2.25 = $ 6.75
3 x Muffin @ $2.75 = $ 8.25
Subtotal: 15.0
Tip( 10 ): $ 1.5
Tax( 8.875 %): $ 1.33
Total : $ 17.83
Thank you :)!
def campus_cafe():
    print("---Campus Cafe---")
    #printing part of the menu#
    print("Coffee - $2.25")
    #telling user the coffee price#
    print("Muffin - $2.75")
    #telling user the muffin price#
    item_one = "Coffee"
    item_two = "Muffin"

    question = "How many coffees?"
    coffees = int(input(question))
    #getting user input of how many coffees they want#

    question_2 = "how many muffins?"
    muffins = int(input(question_2))
    #getting user input for how many muffins the want#

    question_3 = "Enter tip percent"
    #asking for tip amount#
    tip_percent = int(input(question_3))
    #getting tip amount from user#
    coffee_price = coffees * 2.25
    #calculate coffe price#
    muffin_price = muffins * 2.75
    #calculate muffin price#
    subtotal = coffee_price + muffin_price
    tip = subtotal * (tip_percent/100)
    #calcualting the tip#
    tax_amount = 8.875
    tax = subtotal * (tax_amount/100)
    total = subtotal + tip + tax

    print("---Receipt---")
    print(coffees,"x",item_one,"@ $2.25 =", "$",coffee_price)
    print(muffins,"x",item_two,"@ $2.75 =", "$",muffin_price)
    print("Subtotal:",   "$",round(subtotal,2))
    print ("Tip(", tip_percent,"):",    "$",round(tip,2))
    print("Tax(",tax_amount,"%):",    "$",round(tax,2))
    print("Total",":",     "$",round(total,2))
    print ("Thank you :)!")

    
campus_cafe()
---Campus Cafe---
Coffee - $2.25
Muffin - $2.75
How many coffees?3
how many muffins?3
Enter tip percent10
---Receipt---
3 x Coffee @ $2.25 = $ 6.75
3 x Muffin @ $2.75 = $ 8.25
Subtotal: $ 15.0
Tip( 10 ): $ 1.5
Tax( 8.875 %): $ 1.33
Total : $ 17.83
Thank you :)!

def campus_cafe():
    #print menu
    print("---Campus Cafe---")
    print("Coffee - $2.25")
    print("Muffins - $2.75")

    
def campus_cafe():
    #print menu
    print("---Campus Cafe---")
    print("Coffee - $2.25")
    print("Muffins - $2.75")
    
    question = "How many coffees?"
    #ask user how many coffees they want
    num_coffee = int(input(question))
    #getting info from user
    
    question_2 = "how many muffins?"
    #askin user how many muffins they want
    
    num_muffins = int(input(question_2))
    #getting user input for how many muffins the want

    
def campus_cafe():
    #print menu
    print("---Campus Cafe---")
    print("Coffee - $2.25")
    print("Muffins - $2.75")
    
    question = "How many coffees?"
    #ask user how many coffees they want
    num_coffee = int(input(question))
    #getting info from user
    
    question_2 = "how many muffins?"
    #askin user how many muffins they want
    
    num_muffins = int(input(question_2))
    #getting user input for how many muffins the want
    
    question_3 = "Enter tip percent"
    #asking for tip amount#
    tip_percent = int(input(question_3))
    #getting tip amount from user#
    total_coffee = line_total(2.25, num_coffee)
    total_muffin = line_total(2.75, num_muffins)

    
def campus_cafe():
    #print menu
    print("---Campus Cafe---")
    print("Coffee - $2.25")
    print("Muffins - $2.75")
    
    question = "How many coffees?"
    #ask user how many coffees they want
    num_coffee = int(input(question))
    #getting info from user
    
    question_2 = "how many muffins?"
    #askin user how many muffins they want
    
    num_muffins = int(input(question_2))
    #getting user input for how many muffins the want
    
    question_3 = "Enter tip percent"
    #asking for tip amount#
    tip_percent = int(input(question_3))
    #getting tip amount from user#
    
    coffee_price = coffees * 2.25
    #calculate coffe price#

    muffin_price = muffins * 2.75
    #calculate muffin price#
    
    subtotal = coffee_price + muffin_price
    tip = subtotal * (tip_percent/100)
    #calcualting the tip#
    
    tax_amount = 8.875
    tax = subtotal * (tax_amount/100)
    #calculate the amount of tax
    total = subtotal + tip + tax
    
    total_coffee = line_total(2.25, num_coffee)
    total_muffin = line_total(2.75, num_muffins)
    
def line_total (unit_price, qty):
    
SyntaxError: invalid syntax
def campus_cafe():
    #print menu
    print("---Campus Cafe---")
    print("Coffee - $2.25")
    print("Muffins - $2.75")
    
    question = "How many coffees?"
    #ask user how many coffees they want
    num_coffee = int(input(question))
    #getting info from user
    
    question_2 = "how many muffins?"
    #askin user how many muffins they want
    
    num_muffins = int(input(question_2))
    #getting user input for how many muffins the want
    
    question_3 = "Enter tip percent"
    #asking for tip amount#
    tip_percent = int(input(question_3))
    #getting tip amount from user#
    
    total_coffee = line_total(2.25, num_coffee)
    total_muffin = line_total(2.75, num_muffins)
    
    def line_total (unit_price, qty):
        total = unit_price * qty
        return total
    def format_currency (x):
        formatted_amount = f"${x:,2f}"
        return formatted_amount

    
campus_cafe()
---Campus Cafe---
Coffee - $2.25
Muffins - $2.75
How many coffees?3
how many muffins?3
Enter tip percent10
Traceback (most recent call last):
  File "<pyshell#110>", line 1, in <module>
    campus_cafe()
  File "<pyshell#109>", line 23, in campus_cafe
    total_coffee = line_total(2.25, num_coffee)
UnboundLocalError: cannot access local variable 'line_total' where it is not associated with a value
def campus_cafe():
    #print menu
    print("---Campus Cafe---")
    print("Coffee - $2.25")
    print("Muffins - $2.75")
    
    question = "How many coffees?"
    #ask user how many coffees they want
    num_coffee = int(input(question))
    #getting info from user
    
    question_2 = "how many muffins?"
    #askin user how many muffins they want
    
    num_muffins = int(input(question_2))
    #getting user input for how many muffins the want
    
    question_3 = "Enter tip percent"
    #asking for tip amount#
    tip_percent = int(input(question_3))
    #getting tip amount from user#
    
    
    total_coffee = line_total(2.25, num_coffee)
    total_muffin = line_total(2.75, num_muffins)
    
def line_total (unit_price, qty):
    total = unit_price * qty
    return total

def format_currency (x):
    formatted_amount = f"${x:,2f}"
    return formatted_amount
SyntaxError: invalid syntax
campus_cafe()
---Campus Cafe---
Coffee - $2.25
Muffins - $2.75
How many coffees?3
how many muffins?3
Enter tip percent10
Traceback (most recent call last):
  File "<pyshell#112>", line 1, in <module>
    campus_cafe()
  File "<pyshell#109>", line 23, in campus_cafe
    total_coffee = line_total(2.25, num_coffee)
UnboundLocalError: cannot access local variable 'line_total' where it is not associated with a value
def line_total (unit_price, qty):
    total = unit_price * qty
    return total

def format_currency (x):
    formatted_amount = f"${x:,2f}"
    return formatted_amount

def campus_cafe():
    #print menu
    print("---Campus Cafe---")
    print("Coffee - $2.25")
    print("Muffins - $2.75")
    
    question = "How many coffees?"
    #ask user how many coffees they want
    num_coffee = int(input(question))
    #getting info from user
    
    question_2 = "how many muffins?"
    #askin user how many muffins they want
    
    num_muffins = int(input(question_2))
    #getting user input for how many muffins the want
    
    question_3 = "Enter tip percent"
    #asking for tip amount#
    tip_percent = int(input(question_3))
    #getting tip amount from user#
    
    
    total_coffee = line_total(2.25, num_coffee)
    total_muffin = line_total(2.75, num_muffins)

    
campus_cafe()
---Campus Cafe---
Coffee - $2.25
Muffins - $2.75
How many coffees?3
how many muffins?3
Enter tip percent10

def line_total (unit_price, qty):
    subtotal = unit_price * qty
    return subtotal

def format_currency (x):
    formatted_amount = f"${x:,2f}"
    return formatted_amount

def campus_cafe():
    #print menu
    print("---Campus Cafe---")
    print("Coffee - $2.25")
    print("Muffins - $2.75")
    
    question = "How many coffees?"
    #ask user how many coffees they want
    num_coffee = int(input(question))
    #getting info from user
    
    question_2 = "how many muffins?"
    #askin user how many muffins they want
    
    num_muffins = int(input(question_2))
    #getting user input for how many muffins the want
    
    question_3 = "Enter tip percent"
    #asking for tip amount#
    tip_percent = int(input(question_3))
    #getting tip amount from user#
    
    
    total_coffee = line_total(2.25, num_coffee)
    total_muffin = line_total(2.75, num_muffins)
    
SyntaxError: invalid syntax

def line_total (unit_price, qty):
    subtotal = unit_price * qty
    return subtotal

def format_currency (x):
    formatted_amount = f"${x:,2f}"
    return formatted_amount

def campus_cafe():
    #print menu
    print("---Campus Cafe---")
    print("Coffee - $2.25")
    print("Muffins - $2.75")
    
    question = "How many coffees?"
    #ask user how many coffees they want
    num_coffee = int(input(question))
    #getting info from user
    
    question_2 = "how many muffins?"
    #askin user how many muffins they want
    
    num_muffins = int(input(question_2))
    #getting user input for how many muffins the want
    
    question_3 = "Enter tip percent"
    #asking for tip amount#
    tip_percent = int(input(question_3))
    #getting tip amount from user#
    
    
    total_coffee = line_total(2.25, num_coffee)
    total_muffin = line_total(2.75, num_muffins)

    
def compute_totals(tax_rate, tip, total):
    tax_rate = subtotal * 0.08875
    tip = subtotal * (tip_percent/100)
    total = subtotal + tax_rate + tip
    return tax_rate,tip,subtotal

campus_cafe()
---Campus Cafe---
Coffee - $2.25
Muffins - $2.75
How many coffees?3
how many muffins?3
Enter tip percent10

def line_total (unit_price, qty):
    subtotal = unit_price * qty
    return subtotal

def format_currency (x):
    formatted_amount = f"${x:,2f}"
    return formatted_amount

def campus_cafe():
    #print menu
    print("---Campus Cafe---")
    print("Coffee - $2.25")
    print("Muffins - $2.75")
    
    question = "How many coffees?"
    #ask user how many coffees they want
    num_coffee = int(input(question))
    #getting info from user
    
    question_2 = "how many muffins?"
    #askin user how many muffins they want
    
    num_muffins = int(input(question_2))
    #getting user input for how many muffins the want
    
    question_3 = "Enter tip percent"
    #asking for tip amount#
    tip_percent = int(input(question_3))
    #getting tip amount from user#
    
    
    total_coffee = line_total(2.25, num_coffee)
    total_muffin = line_total(2.75, num_muffins)

    
def compute_totals(tax_rate, tip, total):
    #calculating the tax, tip, and total
    tax_rate = subtotal * 0.08875
    tip = subtotal * (tip_percent/100)
    total = subtotal + tax_rate + tip
    return tax_rate,tip,subtotal
SyntaxError: invalid syntax

def line_total (unit_price, qty):
    subtotal = unit_price * qty
    return subtotal

def format_currency (x):
    formatted_amount = f"${x:,2f}"
    return formatted_amount

def campus_cafe():
    #print menu
    print("---Campus Cafe---")
    print("Coffee - $2.25")
    print("Muffins - $2.75")
    
    question = "How many coffees?"
    #ask user how many coffees they want
    num_coffee = int(input(question))
    #getting info from user
    
    question_2 = "how many muffins?"
    #askin user how many muffins they want
    
    num_muffins = int(input(question_2))
    #getting user input for how many muffins the want
    
    question_3 = "Enter tip percent"
    #asking for tip amount#
    tip_percent = int(input(question_3))
    #getting tip amount from user#
    
    
    total_coffee = line_total(2.25, num_coffee)
    total_muffin = line_total(2.75, num_muffins)

    
def compute_totals(tax_rate, tip, total):
    #calculating the tax, tip, and total
    tax_rate = subtotal * 0.08875
    tip = subtotal * (tip_percent/100)
    total = subtotal + tax_rate + tip
    return tax_rate,tip,subtotal



def line_total (unit_price, qty):
    subtotal = unit_price * qty
    return subtotal

def format_currency (x):
    formatted_amount = f"${x:,2f}"
    return formatted_amount

def compute_totals(tax_rate, tip, total):
    #calculating the tax, tip, and total
    tax_rate = subtotal * 0.08875
    tip = subtotal * (tip_percent/100)
    total = subtotal + tax_rate + tip
    return tax_rate,tip,subtotal

def print_receipt (total_coffee,total_muffin,tip_percent,tax_rate):
    #add the total_coffee and total_muffin to get the subtotal

    #get the other values
    tax, tip, total = compute_totals(tax_rate, tip, total)


def line_total (unit_price, qty):
    subtotal = unit_price * qty
    return subtotal

def format_currency (x):
    formatted_amount = f"${x:,2f}"
    return formatted_amount

def compute_totals(tax_rate, tip, total):
    #calculating the tax, tip, and total
    tax_rate = subtotal * 0.08875
    tip = subtotal * (tip_percent/100)
    total = subtotal + tax_rate + tip
    return tax_rate,tip,total

def print_receipt (total_coffee,total_muffin,tip_percent,tax_rate):
    #add the total_coffee and total_muffin to get the subtotal

    #get the other values
    tax, tip, total = compute_totals(tax_rate, tip, total)
    
SyntaxError: invalid syntax

def line_total (unit_price, qty):
    subtotal = unit_price * qty
    return subtotal

def format_currency (x):
    formatted_amount = f"${x:,2f}"
    return formatted_amount

def compute_totals(tax_rate, tip, total):
    #calculating the tax, tip, and total
    tax_rate = subtotal * 0.08875
    tip = subtotal * (tip_percent/100)
    total = subtotal + tax_rate + tip
    return tax_rate,tip,total

def print_receipt (total_coffee,total_muffin,tip_percent,tax_rate):
    #add the total_coffee and total_muffin to get the subtotal

    #get the other values
    tax, tip, total = compute_totals(tax_rate, tip, total)
    print("---Receipt---")

    
def campus_cafe():
    #print menu
    print("---Campus Cafe---")
    print("Coffee - $2.25")
    print("Muffins - $2.75")
    
    question = "How many coffees?"
    #ask user how many coffees they want
    num_coffee = int(input(question))
    #getting info from user
    
    question_2 = "how many muffins?"
    #askin user how many muffins they want
    
    num_muffins = int(input(question_2))
    #getting user input for how many muffins the want
    
    question_3 = "Enter tip percent"
    #asking for tip amount#
    tip_percent = int(input(question_3))
    #getting tip amount from user#
    
    
    total_coffee = line_total(2.25, num_coffee)
    total_muffin = line_total(2.75, num_muffins)


    
campus_cafe()
---Campus Cafe---
Coffee - $2.25
Muffins - $2.75
How many coffees?3
how many muffins?3
Enter tip percent10

def line_total (unit_price, qty):
    subtotal = unit_price * qty
    return subtotal

def format_currency (x):
    formatted_amount = f"${x:,2f}"
    return formatted_amount

def compute_totals(tax_rate, tip, total):
    #calculating the tax, tip, and total
    tax_rate = subtotal * 0.08875
    tip = subtotal * (tip_percent/100)
    total = subtotal + tax_rate + tip
    return tax_rate,tip,total

def print_receipt (total_coffee,total_muffin,tip_percent,tax_rate):
    #add the total_coffee and total_muffin to get the subtotal

    #get the other values
    tax, tip, total = compute_totals(tax_rate, tip, total)
    print("---Receipt---")

  

def line_total (unit_price, qty):
    subtotal = unit_price * qty
    return subtotal

def format_currency (x):
    formatted_amount = f"${x:,2f}"
    return formatted_amount

def compute_totals(subtotal,tax_rate, tip, total):
    #calculating the tax, tip, and total
    tax_rate = subtotal * 0.08875
    tip = subtotal * (tip_percent/100)
    total = subtotal + tax_rate + tip
    return tax_rate,tip,total

def line_total (unit_price, qty):
    total = unit_price * qty
    return total

def format_currency (x):
    formatted_amount = f"${x:,2f}"
    return formatted_amount

def compute_totals(subtotal,tax_rate, tip, total):
    #calculating the tax, tip, and total
    subtotal = total_coffee + total_muffin
    tax_rate = subtotal * 0.08875
    tip = subtotal * (tip_percent/100)
    total = subtotal + tax_rate + tip
    return tax_rate,tip,total

def print_receipt (total_coffee,total_muffin,tip_percent,tax_rate):
    #add the total_coffee and total_muffin to get the subtotal

    #get the other values
    tax, tip, total = compute_totals(tax_rate, tip, total)
    print("---Receipt---")
    print(qty,"X",item_one,"@ $2.25 = $"total_coffee)
    
SyntaxError: invalid syntax. Perhaps you forgot a comma?


def line_total (unit_price, qty):
    subtotal = unit_price * qty
    return subtotal

def format_currency (x):
    formatted_amount = f"${x:,2f}"
    return formatted_amount

def compute_totals(subtotal,tax_rate, tip, total):
    #calculating the tax, tip, and total
    subtotal = total_coffee + total_muffin
    tax_rate = subtotal * 0.08875
    tip = subtotal * (tip_percent/100)
    total = subtotal + tax_rate + tip
    return tax_rate,tip,total

def print_receipt (total_coffee,total_muffin,tip_percent,tax_rate):
    #add the total_coffee and total_muffin to get the subtotal

    #get the other values
    tax, tip, total = compute_totals(tax_rate, tip, total)
    print("---Receipt---")
    print(qty,"X",item_one,"@ $2.25 = $",total_coffee)
    print(qty,"X",item_two,"@ $2.75 = $",total_muffin)
    print("Tax (8.875$):", tax_rate)
    print("Tip (",tip_percent,"%):",tip)
    print("TOTAL: $",total)

    
def campus_cafe():
    #print menu
    print("---Campus Cafe---")
    print("Coffee - $2.25")
    print("Muffins - $2.75")
    
    question = "How many coffees?"
    #ask user how many coffees they want
    num_coffee = int(input(question))
    #getting info from user
    
    question_2 = "how many muffins?"
    #askin user how many muffins they want
    
    num_muffins = int(input(question_2))
    #getting user input for how many muffins the want
    
    question_3 = "Enter tip percent"
    #asking for tip amount#
    tip_percent = int(input(question_3))
    #getting tip amount from user#
    item_one = "Coffee"
    item_two = "Muffin
    
    total_coffee = line_total(2.25, num_coffee)
    total_muffin = line_total(2.75, num_muffins)
    
SyntaxError: unterminated string literal (detected at line 23)
def campus_cafe():
    #print menu
    print("---Campus Cafe---")
    print("Coffee - $2.25")
    print("Muffins - $2.75")

    question = "How many coffees?"
    #ask user how many coffees they want
    num_coffee = int(input(question))
    #getting info from user

    question_2 = "how many muffins?"
    #askin user how many muffins they want

    num_muffins = int(input(question_2))
    #getting user input for how many muffins the want

    question_3 = "Enter tip percent"
    #asking for tip amount#
    tip_percent = int(input(question_3))
    #getting tip amount from user#
    item_one = "Coffee"
    item_two = "Muffin

    total_coffee = line_total(2.25, num_coffee)
    total_muffin = line_total(2.75, num_muffins)


KeyboardInterrupt
KeyboardInterrupt
def line_total (unit_price, qty):
    subtotal = unit_price * qty
    return subtotal

def format_currency (x):
    formatted_amount = f"${x:,2f}"
    return formatted_amount

def compute_totals(subtotal,tax_rate, tip, total):
    #calculating the tax, tip, and total
    subtotal = total_coffee + total_muffin
    tax_rate = subtotal * 0.08875
    tip = subtotal * (tip_percent/100)
    total = subtotal + tax_rate + tip
    return tax_rate,tip,total



def line_total (unit_price, qty):
    total = unit_price * qty
    return total

def format_currency (x):
    formatted_amount = f"${x:,2f}"
    return formatted_amount

def compute_totals(subtotal,tax_rate, tip, total):
    #calculating the tax, tip, and total
    subtotal = total_coffee + total_muffin
    tax_rate = subtotal * 0.08875
    tip = subtotal * (tip_percent/100)
    total = subtotal + tax_rate + tip
    return tax_rate,tip,total

def campus_cafe():
    #print menu
    print("---Campus Cafe---")
    print("Coffee - $2.25")
    print("Muffins - $2.75")
    
    question = "How many coffees?"
    #ask user how many coffees they want
    num_coffee = int(input(question))
    #getting info from user
    
    question_2 = "how many muffins?"
    #askin user how many muffins they want
    
    num_muffins = int(input(question_2))
    #getting user input for how many muffins the want
    
    question_3 = "Enter tip percent"
    #asking for tip amount#
    tip_percent = int(input(question_3))
    #getting tip amount from user#
    item_one = "Coffee"
    item_two = "Muffin"
    
    total_coffee = line_total(2.25, num_coffee)
    total_muffin = line_total(2.75, num_muffins)

    
campus_cafe()
---Campus Cafe---
Coffee - $2.25
Muffins - $2.75
How many coffees?3
how many muffins?3
Enter tip percent10


def line_total (unit_price, qty):
    total = unit_price * qty
    return total

def format_currency (x):
    formatted_amount = f"${x:,2f}"
    return formatted_amount

def compute_totals(subtotal,tax_rate, tip, total):
    #calculating the tax, tip, and total
    subtotal = total_coffee + total_muffin
    tax_rate = subtotal * 0.08875
    tip = subtotal * (tip_percent/100)
    total = subtotal + tax_rate + tip
    return tax_rate,tip,total

def print_receipt (total_coffee,total_muffin,tip_percent,tax_rate):
    #add the total_coffee and total_muffin to get the subtotal

    #get the other values
    tax, tip, total = compute_totals(tax_rate, tip, total)
    print("---Receipt---")
    print(qty,"X",item_one,"@ $2.25 = $",total_coffee)
    print(qty,"X",item_two,"@ $2.75 = $",total_muffin)
    print("Tax (8.875$):", tax_rate)
    print("Tip (",tip_percent,"%):",tip)
    print("TOTAL: $",total)

    
def campus_cafe():
    #print menu
    print("---Campus Cafe---")
    print("Coffee - $2.25")
    print("Muffins - $2.75")
    
    question = "How many coffees?"
    #ask user how many coffees they want
    num_coffee = int(input(question))
    #getting info from user
    
    question_2 = "how many muffins?"
    #askin user how many muffins they want
    
    num_muffins = int(input(question_2))
    #getting user input for how many muffins the want
    
    question_3 = "Enter tip percent"
    #asking for tip amount#
    tip_percent = int(input(question_3))
    #getting tip amount from user#
    item_one = "Coffee"
    item_two = "Muffin"
    
    total_coffee = line_total(2.25, num_coffee)
    total_muffin = line_total(2.75, num_muffins)

    
campus_cafe()
---Campus Cafe---
Coffee - $2.25
Muffins - $2.75
How many coffees?3
how many muffins?3
Enter tip percent10

def line_total (unit_price, qty):
    total = unit_price * qty
    return total

def format_currency (x):
    formatted_amount = f"${x:,2f}"
    return formatted_amount

def compute_totals(subtotal,tax_rate, tip, total):
    #calculating the tax, tip, and total
    subtotal = total_coffee + total_muffin
    tax_rate = subtotal * 0.08875
    tip = subtotal * (tip_percent/100)
    total = subtotal + tax_rate + tip
    return tax_rate,tip,total

def print_receipt (total_coffee,total_muffin,tip_percent,tax_rate):
    #add the total_coffee and total_muffin to get the subtotal

    #get the other values
    tax, tip, total = compute_totals(tax_rate, tip, total)
    print("---Receipt---")
    print(qty,"X",item_one,"@ $2.25 = $",total_coffee)
    print(qty,"X",item_two,"@ $2.75 = $",total_muffin)
    print("Tax (8.875$):", tax_rate)
    print("Tip (",tip_percent,"%):",tip)
    print("TOTAL: $",total)

    
def campus_cafe():
    #print menu
    print("---Campus Cafe---")
    print("Coffee - $2.25")
    print("Muffins - $2.75")
    
    question = "How many coffees?"
    #ask user how many coffees they want
    num_coffee = int(input(question))
    #getting info from user
    
    question_2 = "how many muffins?"
    #askin user how many muffins they want
    
    num_muffins = int(input(question_2))
    #getting user input for how many muffins the want
    
    question_3 = "Enter tip percent"
    #asking for tip amount#
    tip_percent = int(input(question_3))
    #getting tip amount from user#
    item_one = "Coffee"
    item_two = "Muffin"
    
    total_coffee = line_total(2.25, num_coffee)
    total_muffin = line_total(2.75, num_muffins)
    
SyntaxError: invalid syntax

def line_total (unit_price, qty):
    total = unit_price * qty
    return total

def format_currency (x):
    formatted_amount = f"${x:,2f}"
    return formatted_amount

def compute_totals(subtotal,tax_rate, tip, total):
    #calculating the tax, tip, and total
    subtotal = total_coffee + total_muffin
    tax_rate = subtotal * 0.08875
    tip = subtotal * (tip_percent/100)
    total = subtotal + tax_rate + tip
    return tax_rate,tip,total

def print_receipt (total_coffee,total_muffin,tip_percent,tax_rate):
    #add the total_coffee and total_muffin to get the subtotal

    #get the other values
    tax, tip, total = compute_totals(tax_rate, tip, total)
    print("---Receipt---")
    print(qty,"X",item_one,"@ $2.25 = $",total_coffee)
    print(qty,"X",item_two,"@ $2.75 = $",total_muffin)
    print("Tax (8.875$):", tax_rate)
    print("Tip (",tip_percent,"%):",tip)
    print("TOTAL: $",total)

    
def campus_cafe():
    #print menu
    print("---Campus Cafe---")
    print("Coffee - $2.25")
    print("Muffins - $2.75")
    
    question = "How many coffees?"
    #ask user how many coffees they want
    num_coffee = int(input(question))
    #getting info from user
    
    question_2 = "how many muffins?"
    #askin user how many muffins they want
    
    num_muffins = int(input(question_2))
    #getting user input for how many muffins the want
    
    question_3 = "Enter tip percent"
    #asking for tip amount#
    tip_percent = int(input(question_3))
    #getting tip amount from user#
    item_one = "Coffee"
    item_two = "Muffin"
    
    total_coffee = line_total(2.25, num_coffee)
    total_muffin = line_total(2.75, num_muffins)

    
def line_total (unit_price, qty):
    total = unit_price * qty
    return total

def format_currency (x):
    formatted_amount = f"${x:,2f}"
    return formatted_amount

def compute_totals(subtotal,tax_rate, tip, total):
    #calculating the tax, tip, and total
    subtotal = total_coffee + total_muffin
    tax_rate = subtotal * 0.08875
    tip = subtotal * (tip_percent/100)
    total = subtotal + tax_rate + tip
    return tax_rate,tip,total

def print_receipt (total_coffee,total_muffin,tip_percent,tax_rate):
    #add the total_coffee and total_muffin to get the subtotal

    #get the other values
    tax, tip, total = compute_totals(tax_rate, tip, total)
    print("---Receipt---")
    print(qty,"X",item_one,"@ $2.25 = $",total_coffee)
    print(qty,"X",item_two,"@ $2.75 = $",total_muffin)
    print("Tax (8.875$):", tax_rate)
    print("Tip (",tip_percent,"%):",tip)
    print("TOTAL: $",total)
    print("Thank you!")

    
def campus_cafe():
    #print menu
    print("---Campus Cafe---")
    print("Coffee - $2.25")
    print("Muffins - $2.75")
    
    question = "How many coffees?"
    #ask user how many coffees they want
    num_coffee = int(input(question))
    #getting info from user
    
    question_2 = "how many muffins?"
    #askin user how many muffins they want
    
    num_muffins = int(input(question_2))
    #getting user input for how many muffins the want
    
    question_3 = "Enter tip percent"
    #asking for tip amount#
    tip_percent = int(input(question_3))
    #getting tip amount from user#
    item_one = "Coffee"
    item_two = "Muffin"
    
    total_coffee = line_total(2.25, num_coffee)
    total_muffin = line_total(2.75, num_muffins)
    
    print_receipt (total_coffee,total_muffin,tip_percent,tax_rate)

    

campus_cafe()
---Campus Cafe---
Coffee - $2.25
Muffins - $2.75
How many coffees?3
how many muffins?3
Enter tip percent10
Traceback (most recent call last):
  File "<pyshell#278>", line 1, in <module>
    campus_cafe()
  File "<pyshell#276>", line 28, in campus_cafe
    print_receipt (total_coffee,total_muffin,tip_percent,tax_rate)
NameError: name 'tax_rate' is not defined


def line_total (unit_price, qty):
    total = unit_price * qty
    return total

def format_currency (x):
    formatted_amount = f"${x:,2f}"
    return formatted_amount

def compute_totals(subtotal,tax, tip, total):
    #calculating the tax, tip, and total
    subtotal = total_coffee + total_muffin
    tax = subtotal * tax_rate
    tip = subtotal * (tip_percent/100)
    total = subtotal + tax + tip
    return tax,tip,total

def print_receipt (total_coffee,total_muffin,tip_percent,tax_rate):
    #add the total_coffee and total_muffin to get the subtotal

    #get the other values
    tax, tip, total = compute_totals(tax_rate, tip, total)
    print("---Receipt---")
    print(qty,"X",item_one,"@ $2.25 = $",total_coffee)
    print(qty,"X",item_two,"@ $2.75 = $",total_muffin)
    print("Tax (8.875$):", tax)
    print("Tip (",tip_percent,"%):",tip)
    print("TOTAL: $",total)
    print("Thank you!")

    
def campus_cafe():
    #print menu
    print("---Campus Cafe---")
    print("Coffee - $2.25")
    print("Muffins - $2.75")
    
    question = "How many coffees?"
    #ask user how many coffees they want
    num_coffee = int(input(question))
    #getting info from user
    
    question_2 = "how many muffins?"
    #askin user how many muffins they want
    
    num_muffins = int(input(question_2))
    #getting user input for how many muffins the want
    
    question_3 = "Enter tip percent"
    #asking for tip amount#
    tip_percent = int(input(question_3))
    #getting tip amount from user#
    
    item_one = "Coffee"
    item_two = "Muffin"
    
    tax_rate = 0.08875
    
    total_coffee = line_total(2.25, num_coffee)
    total_muffin = line_total(2.75, num_muffins)
    
    print_receipt (total_coffee,total_muffin,tip_percent,tax)

    
def line_total (unit_price, qty):
    total = unit_price * qty
    return total

def format_currency (x):
    formatted_amount = f"${x:,2f}"
    return formatted_amount

def compute_totals(subtotal,tax, tip, total):
    #calculating the tax, tip, and total
    subtotal = total_coffee + total_muffin
    tax = subtotal * tax_rate
    tip = subtotal * (tip_percent/100)
    total = subtotal + tax + tip
    return tax,tip,total

def print_receipt (total_coffee,total_muffin,tip_percent,tax):
    #add the total_coffee and total_muffin to get the subtotal

    #get the other values
    tax, tip, total = compute_totals(tax_rate, tip, total)
    print("---Receipt---")
    print(qty,"X",item_one,"@ $2.25 = $",total_coffee)
    print(qty,"X",item_two,"@ $2.75 = $",total_muffin)
    print("Tax (8.875$):", tax)
    print("Tip (",tip_percent,"%):",tip)
    print("TOTAL: $",total)
    print("Thank you!")

    
def campus_cafe():
    #print menu
    print("---Campus Cafe---")
    print("Coffee - $2.25")
    print("Muffins - $2.75")
    
    question = "How many coffees?"
    #ask user how many coffees they want
    num_coffee = int(input(question))
    #getting info from user
    
    question_2 = "how many muffins?"
    #askin user how many muffins they want
    
    num_muffins = int(input(question_2))
    #getting user input for how many muffins the want
    
    question_3 = "Enter tip percent"
    #asking for tip amount#
    tip_percent = int(input(question_3))
    #getting tip amount from user#
    
    item_one = "Coffee"
    item_two = "Muffin"
    
    tax_rate = 0.08875
    
    total_coffee = line_total(2.25, num_coffee)
    total_muffin = line_total(2.75, num_muffins)
    
    print_receipt (total_coffee,total_muffin,tip_percent,tax)

    
campus_cafe()
---Campus Cafe---
Coffee - $2.25
Muffins - $2.75
How many coffees?3
how many muffins?
Traceback (most recent call last):
  File "<pyshell#301>", line 1, in <module>
    campus_cafe()
  File "<pyshell#300>", line 15, in campus_cafe
    num_muffins = int(input(question_2))
ValueError: invalid literal for int() with base 10: ''
campus_cafe()
---Campus Cafe---
Coffee - $2.25
Muffins - $2.75
How many coffees?3
how many muffins?3
Enter tip percent10
Traceback (most recent call last):
  File "<pyshell#302>", line 1, in <module>
    campus_cafe()
  File "<pyshell#300>", line 31, in campus_cafe
    print_receipt (total_coffee,total_muffin,tip_percent,tax)
NameError: name 'tax' is not defined. Did you mean: 'max'?

def line_total (unit_price, qty):
    total = unit_price * qty
    return total

def format_currency (x):
    formatted_amount = f"${x:,2f}"
    return formatted_amount

def compute_totals(subtotal,tax_rate,tip_percent):
    #calculating the tax, tip, and total
    subtotal = total_coffee + total_muffin
    tax = subtotal * tax_rate
    tip = subtotal * (tip_percent/100)
    total = subtotal + tax + tip
    return tax,tip,total

def print_receipt (total_coffee,total_muffin,tip_percent,tax_rate):
    #add the total_coffee and total_muffin to get the subtotal

    #get the other values
    tax, tip, total = compute_totals(tax_rate, tip, total)
    print("---Receipt---")
    print(qty,"X",item_one,"@ $2.25 = $",total_coffee)
    print(qty,"X",item_two,"@ $2.75 = $",total_muffin)
    print("Tax (8.875$):", tax)
    print("Tip (",tip_percent,"%):",tip)
    print("TOTAL: $",total)
    print("Thank you!")

    
def campus_cafe():
    #print menu
    print("---Campus Cafe---")
    print("Coffee - $2.25")
    print("Muffins - $2.75")
    
    question = "How many coffees?"
    #ask user how many coffees they want
    num_coffee = int(input(question))
    #getting info from user
    
    question_2 = "how many muffins?"
    #askin user how many muffins they want
    
    num_muffins = int(input(question_2))
    #getting user input for how many muffins the want
    
    question_3 = "Enter tip percent"
    #asking for tip amount#
    tip_percent = int(input(question_3))
    #getting tip amount from user#
    
    item_one = "Coffee"
    item_two = "Muffin"
    
    tax_rate = 0.08875
    
    total_coffee = line_total(2.25, num_coffee)
    total_muffin = line_total(2.75, num_muffins)
    
    print_receipt (total_coffee,total_muffin,tip_percent,tax_rate)

    
campus_cafe()
---Campus Cafe---
Coffee - $2.25
Muffins - $2.75

How many coffees?3
how many muffins?3
Enter tip percent10
Traceback (most recent call last):
  File "<pyshell#314>", line 1, in <module>
    campus_cafe()
  File "<pyshell#313>", line 31, in campus_cafe
    print_receipt (total_coffee,total_muffin,tip_percent,tax_rate)
  File "<pyshell#311>", line 5, in print_receipt
    tax, tip, total = compute_totals(tax_rate, tip, total)
UnboundLocalError: cannot access local variable 'tip' where it is not associated with a value
def line_total (unit_price, qty):
    total = unit_price * qty
    return total

def format_currency (x):
    formatted_amount = f"${x:,2f}"
    return formatted_amount

def compute_totals(subtotal,tax_rate,tip_percent):
    #calculating the tax, tip, and total
    subtotal = total_coffee + total_muffin
    tax = subtotal * tax_rate
    tip = subtotal * (tip_percent/100)
    total = subtotal + tax + tip
    return tax,tip,total

def print_receipt (total_coffee,total_muffin,tip_percent,tax_rate):
    #add the total_coffee and total_muffin to get the subtotal

    #get the other values
    tax, tip, total = compute_totals(tax_rate, tip_percent, total)
    print("---Receipt---")
    print(qty,"X",item_one,"@ $2.25 = $",total_coffee)
    print(qty,"X",item_two,"@ $2.75 = $",total_muffin)
    print("Tax (8.875$):", tax)
    print("Tip (",tip_percent,"%):",tip)
    print("TOTAL: $",total)
    print("Thank you!")

    
campus_cafe()
---Campus Cafe---
Coffee - $2.25
Muffins - $2.75
How many coffees?
Traceback (most recent call last):
  File "<pyshell#323>", line 1, in <module>
    campus_cafe()
  File "<pyshell#313>", line 9, in campus_cafe
    num_coffee = int(input(question))
ValueError: invalid literal for int() with base 10: ''
campus_cafe()
---Campus Cafe---
Coffee - $2.25
Muffins - $2.75
How many coffees?3
how many muffins?3
Enter tip percent10
Traceback (most recent call last):
  File "<pyshell#324>", line 1, in <module>
    campus_cafe()
  File "<pyshell#313>", line 31, in campus_cafe
    print_receipt (total_coffee,total_muffin,tip_percent,tax_rate)
  File "<pyshell#322>", line 5, in print_receipt
    tax, tip, total = compute_totals(tax_rate, tip_percent, total)
UnboundLocalError: cannot access local variable 'total' where it is not associated with a value
def line_total (unit_price, qty):
    total = unit_price * qty
    return total

def format_currency (x):
    formatted_amount = f"${x:,2f}"
    return formatted_amount

def compute_totals(subtotal,tax_rate,tip_percent):
    #calculating the tax, tip, and total
    subtotal = total_coffee + total_muffin
    tax = subtotal * tax_rate
    tip = subtotal * (tip_percent/100)
    total = subtotal + tax + tip
    return tax,tip,total

def print_receipt (total_coffee,total_muffin,tip_percent,tax_rate):
    #add the total_coffee and total_muffin to get the subtotal

    #get the other values
    tax, tip, total = compute_totals(subtotal,tax_rate, tip_percent)
    print("---Receipt---")
    print(qty,"X",item_one,"@ $2.25 = $",total_coffee)
    print(qty,"X",item_two,"@ $2.75 = $",total_muffin)
    print("Tax (8.875$):", tax)
    print("Tip (",tip_percent,"%):",tip)
    print("TOTAL: $",total)
    print("Thank you!")

    
def campus_cafe():
    #print menu
    print("---Campus Cafe---")
    print("Coffee - $2.25")
    print("Muffins - $2.75")
    
    question = "How many coffees?"
    #ask user how many coffees they want
    num_coffee = int(input(question))
    #getting info from user
    
    question_2 = "how many muffins?"
    #askin user how many muffins they want
    
    num_muffins = int(input(question_2))
    #getting user input for how many muffins the want
    
    question_3 = "Enter tip percent"
    #asking for tip amount#
    tip_percent = int(input(question_3))
    #getting tip amount from user#
    
    item_one = "Coffee"
    item_two = "Muffin"
    
    tax_rate = 0.08875
    
    total_coffee = line_total(2.25, num_coffee)
    total_muffin = line_total(2.75, num_muffins)
    
    print_receipt (total_coffee,total_muffin,tip_percent,tax_rate)

    
campu_cafe()
Traceback (most recent call last):
  File "<pyshell#334>", line 1, in <module>
    campu_cafe()
NameError: name 'campu_cafe' is not defined. Did you mean: 'campus_cafe'?
campus_cafe()
---Campus Cafe---
Coffee - $2.25
Muffins - $2.75
How many coffees?3
how many muffins?3
Enter tip percent10
Traceback (most recent call last):
  File "<pyshell#335>", line 1, in <module>
    campus_cafe()
  File "<pyshell#333>", line 31, in campus_cafe
    print_receipt (total_coffee,total_muffin,tip_percent,tax_rate)
  File "<pyshell#331>", line 5, in print_receipt
    tax, tip, total = compute_totals(subtotal,tax_rate, tip_percent)
NameError: name 'subtotal' is not defined
def line_total (unit_price, qty):
    total = unit_price * qty
    return total

def format_currency (x):
    formatted_amount = f"${x:,2f}"
    return formatted_amount

def compute_totals(subtotal,tax_rate,tip_percent):
    #calculating the tax, tip, and total
    tax = subtotal * tax_rate
    tip = subtotal * (tip_percent/100)
    total = subtotal + tax + tip
    return tax,tip,total

def print_receipt (total_coffee,total_muffin,tip_percent,tax_rate):
    #add the total_coffee and total_muffin to get the subtotal

    #get the other values
    tax, tip, total = compute_totals(subtotal,tax_rate, tip_percent)
    print("---Receipt---")
    print(qty,"X",item_one,"@ $2.25 = $",total_coffee)
    print(qty,"X",item_two,"@ $2.75 = $",total_muffin)
    print("Tax (8.875$):", tax)
    print("Tip (",tip_percent,"%):",tip)
    print("TOTAL: $",total)
    print("Thank you!")

    
  #print menu
    print("---Campus Cafe---")
    print("Coffee - $2.25")
    print("Muffins - $2.75")
    
    question = "How many coffees?"
    #ask user how many coffees they want
    num_coffee = int(input(question))
    #getting info from user
    
    question_2 = "how many muffins?"
    #askin user how many muffins they want
    
    num_muffin = int(input(question_2))
    #getting user input for how many muffins the want
    
    question_3 = "Enter tip percent"
    #asking for tip amount#
    tip_percent = int(input(question_3))
    #getting tip amount from user#
    
    item_one = "Coffee"
    item_two = "Muffin"
    
    tax_rate = 0.08875
    subtotal = total_coffee + total_muffin
    
    total_coffee = line_total(2.25, num_coffee)
    total_muffin = line_total(2.75, num_muffin)
    
    print_receipt (total_coffee,total_muffin,tip_percent,tax_rate)
    
SyntaxError: unexpected indent

def line_total (unit_price, qty):
    total = unit_price * qty
    return total

def format_currency (x):
    formatted_amount = f"${x:,2f}"
    return formatted_amount

def compute_totals(subtotal,tax_rate,tip_percent):
    #calculating the tax, tip, and total
    tax = subtotal * tax_rate
    tip = subtotal * (tip_percent/100)
    total = subtotal + tax + tip
    return tax,tip,total


def print_receipt (total_coffee,total_muffin,tip_percent,tax_rate):
    #add the total_coffee and total_muffin to get the subtotal

    #get the other values
    tax, tip, total = compute_totals(subtotal,tax_rate, tip_percent)
    print("---Receipt---")
    print(qty,"X",item_one,"@ $2.25 = $",total_coffee)
    print(qty,"X",item_two,"@ $2.75 = $",total_muffin)
    print("Tax (8.875$):", tax)
    print("Tip (",tip_percent,"%):",tip)
    print("TOTAL: $",total)
    print("Thank you!")

    
def campus_cafe():
    #print menu
    print("---Campus Cafe---")
    print("Coffee - $2.25")
    print("Muffins - $2.75")
    
    question = "How many coffees?"
    #ask user how many coffees they want
    num_coffee = int(input(question))
    #getting info from user
    
    question_2 = "how many muffins?"
    #askin user how many muffins they want
    
    num_muffins = int(input(question_2))
    #getting user input for how many muffins the want
    
    question_3 = "Enter tip percent"
    #asking for tip amount#
    tip_percent = int(input(question_3))
    #getting tip amount from user#
    
    item_one = "Coffee"
    item_two = "Muffin"
    
    tax_rate = 0.08875
    
    total_coffee = line_total(2.25, num_coffee)
    total_muffin = line_total(2.75, num_muffins)
    
    print_receipt (total_coffee,total_muffin,tip_percent,tax_rate)

campu_cafe()
Traceback (most recent call last):
  File "<pyshell#356>", line 1, in <module>
    campu_cafe()
NameError: name 'campu_cafe' is not defined. Did you mean: 'campus_cafe'?
campus_cafe()
---Campus Cafe---
Coffee - $2.25
Muffins - $2.75
How many coffees?3
how many muffins?3
Enter tip percent10
Traceback (most recent call last):
  File "<pyshell#357>", line 1, in <module>
    campus_cafe()
  File "<pyshell#355>", line 31, in campus_cafe
    print_receipt (total_coffee,total_muffin,tip_percent,tax_rate)
  File "<pyshell#353>", line 5, in print_receipt
    tax, tip, total = compute_totals(subtotal,tax_rate, tip_percent)
NameError: name 'subtotal' is not defined
def line_total (unit_price, qty):
    total = unit_price * qty
    return total

def format_currency (x):
    formatted_amount = f"${x:,2f}"
    return formatted_amount

def compute_totals(subtotal,tax_rate,tip_percent):
    #calculating the tax, tip, and total
    tax = subtotal * tax_rate
    tip = subtotal * (tip_percent/100)
    total = subtotal + tax + tip
    return tax,tip,total

def print_receipt (total_coffee,total_muffin,tip_percent,tax_rate):
    #add the total_coffee and total_muffin to get the subtotal

    #get the other values
    tax, tip, total = compute_totals(subtotal,tax_rate, tip_percent)
    print("---Receipt---")
    print(qty,"X",item_one,"@ $2.25 = $",total_coffee)
    print(qty,"X",item_two,"@ $2.75 = $",total_muffin)
    print("Tax (8.875$):", tax)
    print("Tip (",tip_percent,"%):",tip)
    print("TOTAL: $",total)
    print("Thank you!")

    
def campus_cafe():
    #print menu
    print("---Campus Cafe---")
    print("Coffee - $2.25")
    print("Muffins - $2.75")
    
    question = "How many coffees?"
    #ask user how many coffees they want
    num_coffee = int(input(question))
    #getting info from user
    
    question_2 = "how many muffins?"
    #askin user how many muffins they want
    
    num_muffins = int(input(question_2))
    #getting user input for how many muffins the want
    
    question_3 = "Enter tip percent"
    #asking for tip amount#
    tip_percent = int(input(question_3))
    #getting tip amount from user#
    
    item_one = "Coffee"
    item_two = "Muffin"
    
    tax_rate = 0.08875
    subtotal = total_coffee + total_muffin
    
    total_coffee = line_total(2.25, num_coffee)
    total_muffin = line_total(2.75, num_muffins)
    
    print_receipt (total_coffee,total_muffin,tip_percent,tax_rate)

    
campus_cafe()
---Campus Cafe---
Coffee - $2.25
Muffins - $2.75
How many coffees?3
how many muffins?3
Enter tip percent10
Traceback (most recent call last):
  File "<pyshell#368>", line 1, in <module>
    campus_cafe()
  File "<pyshell#367>", line 27, in campus_cafe
    subtotal = total_coffee + total_muffin
UnboundLocalError: cannot access local variable 'total_coffee' where it is not associated with a value
def line_total (unit_price, qty):
    total = unit_price * qty
    return total

def format_currency (x):
    formatted_amount = f"${x:,2f}"
    return formatted_amount

def compute_totals(subtotal,tax_rate,tip_percent):
    #calculating the tax, tip, and total
    subtotal = total_coffee + total_muffin
    tax = subtotal * tax_rate
    tip = subtotal * (tip_percent/100)
    total = subtotal + tax + tip
    return tax,tip,total

def compute_totals(subtotal,tax_rate,tip_percent):
    #calculating the tax, tip, and total
    subtotal = total_coffee + total_muffin
    tax = subtotal * tax_rate
    tip = subtotal * (tip_percent/100)
    total = subtotal + tax + tip
    return tax,tip,total

def print_receipt (total_coffee,total_muffin,tip_percent,tax_rate):
    #add the total_coffee and total_muffin to get the subtotal

    #get the other values
    tax, tip, total = compute_totals(subtotal,tax_rate, tip_percent)
    print("---Receipt---")
    print(qty,"X",item_one,"@ $2.25 = $",total_coffee)
    print(qty,"X",item_two,"@ $2.75 = $",total_muffin)
    print("Tax (8.875$):", tax)
    print("Tip (",tip_percent,"%):",tip)
    print("TOTAL: $",total)
    print("Thank you!")

    
def campus_cafe():
    #print menu
    print("---Campus Cafe---")
    print("Coffee - $2.25")
    print("Muffins - $2.75")
    
    question = "How many coffees?"
    #ask user how many coffees they want
    num_coffee = int(input(question))
    #getting info from user
    
    question_2 = "how many muffins?"
    #askin user how many muffins they want
    
    num_muffins = int(input(question_2))
    #getting user input for how many muffins the want
    
    question_3 = "Enter tip percent"
    #asking for tip amount#
    tip_percent = int(input(question_3))
    #getting tip amount from user#
    
    item_one = "Coffee"
    item_two = "Muffin"
    
    tax_rate = 0.08875
    
    total_coffee = line_total(2.25, num_coffee)
    total_muffin = line_total(2.75, num_muffins)
    subtotal = total_coffee + total_muffin
    
    print_receipt (total_coffee,total_muffin,tip_percent,tax_rate)

    
campus_cafe()
---Campus Cafe---
Coffee - $2.25
Muffins - $2.75
How many coffees?3
how many muffins?2
Enter tip percent10
Traceback (most recent call last):
  File "<pyshell#381>", line 1, in <module>
    campus_cafe()
  File "<pyshell#380>", line 32, in campus_cafe
    print_receipt (total_coffee,total_muffin,tip_percent,tax_rate)
  File "<pyshell#378>", line 5, in print_receipt
    tax, tip, total = compute_totals(subtotal,tax_rate, tip_percent)
NameError: name 'subtotal' is not defined
def line_total (unit_price, qty):
    total = unit_price * qty
    return total

def format_currency (x):
    formatted_amount = f"${x:,2f}"
    return formatted_amount

def compute_totals(subtotal,tax_rate,tip_percent):
    #calculating the tax, tip, and total
    subtotal = total_coffee + total_muffin
    tax = subtotal * tax_rate
    tip = subtotal * (tip_percent/100)
    total = subtotal + tax + tip
    return tax,tip,total

def print_receipt (total_coffee,total_muffin,tip_percent,tax_rate):
    #add the total_coffee and total_muffin to get the subtotal
    subtotal = total_coffee + total_muffin
    #get the other values
    tax, tip, total = compute_totals(subtotal,tax_rate, tip_percent)
    print("---Receipt---")
    print(qty,"X",item_one,"@ $2.25 = $",total_coffee)
    print(qty,"X",item_two,"@ $2.75 = $",total_muffin)
    print("Tax (8.875$):", tax)
    print("Tip (",tip_percent,"%):",tip)
    print("TOTAL: $",total)
    print("Thank you!")

    
def campus_cafe():
    #print menu
    print("---Campus Cafe---")
    print("Coffee - $2.25")
    print("Muffins - $2.75")
    
    question = "How many coffees?"
    #ask user how many coffees they want
    num_coffee = int(input(question))
    #getting info from user
    
    question_2 = "how many muffins?"
    #askin user how many muffins they want
    
    num_muffins = int(input(question_2))
    #getting user input for how many muffins the want
    
    question_3 = "Enter tip percent"
    #asking for tip amount#
    tip_percent = int(input(question_3))
    #getting tip amount from user#
    
    item_one = "Coffee"
    item_two = "Muffin"
    
    tax_rate = 0.08875
    
    total_coffee = line_total(2.25, num_coffee)
    total_muffin = line_total(2.75, num_muffins)
    subtotal = total_coffee + total_muffin
    
    print_receipt (total_coffee,total_muffin,tip_percent,tax_rate)

    
campus_cafe()
---Campus Cafe---
Coffee - $2.25
Muffins - $2.75
How many coffees?3
how many muffins?2
Enter tip percent10
Traceback (most recent call last):
  File "<pyshell#392>", line 1, in <module>
    campus_cafe()
  File "<pyshell#391>", line 32, in campus_cafe
    print_receipt (total_coffee,total_muffin,tip_percent,tax_rate)
  File "<pyshell#389>", line 5, in print_receipt
    tax, tip, total = compute_totals(subtotal,tax_rate, tip_percent)
  File "<pyshell#387>", line 3, in compute_totals
    subtotal = total_coffee + total_muffin
NameError: name 'total_coffee' is not defined

def line_total (unit_price, qty):
    total = unit_price * qty
    return total

def format_currency (x):
    formatted_amount = f"${x:,2f}"
    return formatted_amount

def compute_totals(subtotal,tax_rate,tip_percent):
    #calculating the tax, tip, and total
    total_coffee = line_total(2.25, num_coffee)
    total_muffin = line_total(2.75, num_muffins)
    subtotal = total_coffee + total_muffin
    tax = subtotal * tax_rate
    tip = subtotal * (tip_percent/100)
    total = subtotal + tax + tip
    return tax,tip,total

def print_receipt (total_coffee,total_muffin,tip_percent,tax_rate):
    #add the total_coffee and total_muffin to get the subtotal
    subtotal = total_coffee + total_muffin
    #get the other values
    tax, tip, total = compute_totals(subtotal,tax_rate, tip_percent)
    print("---Receipt---")
    print(qty,"X",item_one,"@ $2.25 = $",total_coffee)
    print(qty,"X",item_two,"@ $2.75 = $",total_muffin)
    print("Tax (8.875$):", tax)
    print("Tip (",tip_percent,"%):",tip)
    print("TOTAL: $",total)
    print("Thank you!")

    
def campus_cafe():
    #print menu
    print("---Campus Cafe---")
    print("Coffee - $2.25")
    print("Muffins - $2.75")
    
    question = "How many coffees?"
    #ask user how many coffees they want
    num_coffee = int(input(question))
    #getting info from user
    
    question_2 = "how many muffins?"
    #askin user how many muffins they want
    
    num_muffins = int(input(question_2))
    #getting user input for how many muffins the want
    
    question_3 = "Enter tip percent"
    #asking for tip amount#
    tip_percent = int(input(question_3))
    #getting tip amount from user#
    
    item_one = "Coffee"
    item_two = "Muffin"
    
    tax_rate = 0.08875
    
    total_coffee = line_total(2.25, num_coffee)
    total_muffin = line_total(2.75, num_muffins)
    subtotal = total_coffee + total_muffin
    
    print_receipt (total_coffee,total_muffin,tip_percent,tax_rate)

    
campu_cafe()
Traceback (most recent call last):
  File "<pyshell#404>", line 1, in <module>
    campu_cafe()
NameError: name 'campu_cafe' is not defined. Did you mean: 'campus_cafe'?
campus_cafe()
---Campus Cafe---
Coffee - $2.25
Muffins - $2.75
How many coffees?3
how many muffins?2
Enter tip percent10
Traceback (most recent call last):
  File "<pyshell#405>", line 1, in <module>
    campus_cafe()
  File "<pyshell#403>", line 32, in campus_cafe
    print_receipt (total_coffee,total_muffin,tip_percent,tax_rate)
  File "<pyshell#401>", line 5, in print_receipt
    tax, tip, total = compute_totals(subtotal,tax_rate, tip_percent)
  File "<pyshell#399>", line 3, in compute_totals
    total_coffee = line_total(2.25, num_coffee)
NameError: name 'num_coffee' is not defined
def line_total (unit_price, qty):
    total = unit_price * qty
    return total

def format_currency (x):
    formatted_amount = f"${x:,2f}"
    return formatted_amount

def compute_totals(subtotal,tax_rate,tip_percent):
    #calculating the tax, tip, and total
    tax = subtotal * tax_rate
    tip = subtotal * (tip_percent/100)
    total = subtotal + tax + tip
    return tax,tip,total

def print_receipt (total_coffee,total_muffin,tip_percent,tax_rate):
    #add the total_coffee and total_muffin to get the subtotal
    subtotal = total_coffee + total_muffin
    #get the other values
    tax, tip, total = compute_totals(subtotal,tax_rate, tip_percent)
    print("---Receipt---")
    print(qty,"X",item_one,"@ $2.25 = $",total_coffee)
    print(qty,"X",item_two,"@ $2.75 = $",total_muffin)
    print("Tax (8.875$):", tax)
    print("Tip (",tip_percent,"%):",tip)
    print("TOTAL: $",total)
    print("Thank you!")

    
def campus_cafe():
    #print menu
    print("---Campus Cafe---")
    print("Coffee - $2.25")
    print("Muffins - $2.75")
    
    question = "How many coffees?"
    #ask user how many coffees they want
    num_coffee = int(input(question))
    #getting info from user
    
    question_2 = "how many muffins?"
    #askin user how many muffins they want
    
    num_muffins = int(input(question_2))
    #getting user input for how many muffins the want
    
    question_3 = "Enter tip percent"
    #asking for tip amount#
    tip_percent = int(input(question_3))
    #getting tip amount from user#
    
    item_one = "Coffee"
    item_two = "Muffin"
    
    tax_rate = 0.08875
    
    total_coffee = line_total(2.25, num_coffee)
    total_muffin = line_total(2.75, num_muffins)
    subtotal = total_coffee + total_muffin
    
    print_receipt (total_coffee,total_muffin,tip_percent,tax_rate)

    
campus_cafe()
---Campus Cafe---
Coffee - $2.25
Muffins - $2.75
How many coffees?3
how many muffins?2
Enter tip percent10
---Receipt---
Traceback (most recent call last):
  File "<pyshell#416>", line 1, in <module>
    campus_cafe()
  File "<pyshell#415>", line 32, in campus_cafe
    print_receipt (total_coffee,total_muffin,tip_percent,tax_rate)
  File "<pyshell#413>", line 7, in print_receipt
    print(qty,"X",item_one,"@ $2.25 = $",total_coffee)
NameError: name 'qty' is not defined
def line_total (unit_price, qty):
    total = unit_price * qty
    return total

def format_currency (x):
    formatted_amount = f"${x:,2f}"
    return formatted_amount

def compute_totals(subtotal,tax_rate,tip_percent):
    #calculating the tax, tip, and total
    tax = subtotal * tax_rate
    tip = subtotal * (tip_percent/100)
    total = subtotal + tax + tip
    return tax,tip,total

def print_receipt (total_coffee,total_muffin,tip_percent,tax_rate):
    #add the total_coffee and total_muffin to get the subtotal
    subtotal = total_coffee + total_muffin
    #get the other values
    tax, tip, total = compute_totals(subtotal,tax_rate, tip_percent)
    print("---Receipt---")
    print(num_coffee,"X",item_one,"@ $2.25 = $",total_coffee)
    print(num_muffin,"X",item_two,"@ $2.75 = $",total_muffin)
    print("Tax (8.875$):", tax)
    print("Tip (",tip_percent,"%):",tip)
    print("TOTAL: $",total)
    print("Thank you!")

    
def campus_cafe():
    #print menu
    print("---Campus Cafe---")
    print("Coffee - $2.25")
    print("Muffins - $2.75")
    
    question = "How many coffees?"
    #ask user how many coffees they want
    num_coffee = int(input(question))
    #getting info from user
    
    question_2 = "how many muffins?"
    #askin user how many muffins they want
    
    num_muffins = int(input(question_2))
    #getting user input for how many muffins the want
    
    question_3 = "Enter tip percent"
    #asking for tip amount#
    tip_percent = int(input(question_3))
    #getting tip amount from user#
    
    item_one = "Coffee"
    item_two = "Muffin"
    
    tax_rate = 0.08875
    
    total_coffee = line_total(2.25, num_coffee)
    total_muffin = line_total(2.75, num_muffins)
    subtotal = total_coffee + total_muffin
    
    print_receipt (total_coffee,total_muffin,tip_percent,tax_rate)

    
campus_cafe()
---Campus Cafe---
Coffee - $2.25
Muffins - $2.75
How many coffees?3
how many muffins?2
Enter tip percent10
---Receipt---
Traceback (most recent call last):
  File "<pyshell#427>", line 1, in <module>
    campus_cafe()
  File "<pyshell#426>", line 32, in campus_cafe
    print_receipt (total_coffee,total_muffin,tip_percent,tax_rate)
  File "<pyshell#424>", line 7, in print_receipt
    print(num_coffee,"X",item_one,"@ $2.25 = $",total_coffee)
NameError: name 'num_coffee' is not defined
def line_total (unit_price, qty):
    total = unit_price * qty
    return total

def format_currency (x):
    formatted_amount = f"${x:,2f}"
    return formatted_amount

def compute_totals(subtotal,tax_rate,tip_percent):
    #calculating the tax, tip, and total
    tax = subtotal * tax_rate
    tip = subtotal * (tip_percent/100)
    total = subtotal + tax + tip
    return tax,tip,total

def print_receipt (total_coffee,total_muffin,tip_percent,tax_rate):
    #add the total_coffee and total_muffin to get the subtotal
    subtotal = total_coffee + total_muffin
    #get the other values
    tax, tip, total = compute_totals(subtotal,tax_rate, tip_percent)
    print("---Receipt---")
    print(num_coffee,"x",item_one,"@ $2.25 = $",total_coffee)
    print(num_muffins,"x",item_two,"@ $2.75 = $",total_muffin)
    print("Tax (8.875$):", tax)
    print("Tip (",tip_percent,"%):",tip)
    print("TOTAL: $",total)
    print("Thank you!")

    
def campus_cafe():
    #print menu
    print("---Campus Cafe---")
    print("Coffee - $2.25")
    print("Muffins - $2.75")
    
    question = "How many coffees?"
    #ask user how many coffees they want
    num_coffee = int(input(question))
    #getting info from user
    
    question_2 = "how many muffins?"
    #askin user how many muffins they want
    
    num_muffins = int(input(question_2))
    #getting user input for how many muffins the want
    
    question_3 = "Enter tip percent"
    #asking for tip amount#
    tip_percent = int(input(question_3))
    #getting tip amount from user#
    
    item_one = "Coffee"
    item_two = "Muffin"
    
    tax_rate = 0.08875
    
    total_coffee = line_total(2.25, num_coffee)
    total_muffin = line_total(2.75, num_muffins)
    subtotal = total_coffee + total_muffin
    
    print_receipt (total_coffee,total_muffin,tip_percent,tax_rate)

    
campus_cafe()
---Campus Cafe---
Coffee - $2.25
Muffins - $2.75
How many coffees?3
how many muffins?2
Enter tip percent15
---Receipt---
Traceback (most recent call last):
  File "<pyshell#438>", line 1, in <module>
    campus_cafe()
  File "<pyshell#437>", line 32, in campus_cafe
    print_receipt (total_coffee,total_muffin,tip_percent,tax_rate)
  File "<pyshell#435>", line 7, in print_receipt
    print(num_coffee,"x",item_one,"@ $2.25 = $",total_coffee)
NameError: name 'num_coffee' is not defined
def line_total (unit_price, qty):
    total = unit_price * qty
    return total

def format_currency (x):
    formatted_amount = f"${x:,2f}"
    return formatted_amount

def compute_totals(subtotal,tax_rate,tip_percent):
    #calculating the tax, tip, and total
    tax = subtotal * tax_rate
    tip = subtotal * (tip_percent/100)
    total = subtotal + tax + tip
    return tax,tip,total

def print_receipt (total_coffee,total_muffin,tip_percent,tax_rate):
    #add the total_coffee and total_muffin to get the subtotal
    subtotal = total_coffee + total_muffin
    num_coffee = int(input(question))
    num_muffins = int(input(question_2))
    #get the other values
    tax, tip, total = compute_totals(subtotal,tax_rate, tip_percent)
    print("---Receipt---")
    print(num_coffee,"x",item_one,"@ $2.25 = $",total_coffee)
    print(num_muffins,"x",item_two,"@ $2.75 = $",total_muffin)
    print("Tax (8.875$):", tax)
    print("Tip (",tip_percent,"%):",tip)
    print("TOTAL: $",total)
    print("Thank you!")

    
def campus_cafe():
    #print menu
    print("---Campus Cafe---")
    print("Coffee - $2.25")
    print("Muffins - $2.75")
    
    question = "How many coffees?"
    #ask user how many coffees they want
    num_coffee = int(input(question))
    #getting info from user
    
    question_2 = "how many muffins?"
    #askin user how many muffins they want
    
    num_muffins = int(input(question_2))
    #getting user input for how many muffins the want
    
    question_3 = "Enter tip percent"
    #asking for tip amount#
    tip_percent = int(input(question_3))
    #getting tip amount from user#
    
    item_one = "Coffee"
    item_two = "Muffin"
    
    tax_rate = 0.08875
    
    total_coffee = line_total(2.25, num_coffee)
    total_muffin = line_total(2.75, num_muffins)
    subtotal = total_coffee + total_muffin
    
    print_receipt (total_coffee,total_muffin,tip_percent,tax_rate)

    
campus_cafe()
---Campus Cafe---
Coffee - $2.25
Muffins - $2.75
How many coffees?3
how many muffins?2
Enter tip percent15
Traceback (most recent call last):
  File "<pyshell#449>", line 1, in <module>
    campus_cafe()
  File "<pyshell#448>", line 32, in campus_cafe
    print_receipt (total_coffee,total_muffin,tip_percent,tax_rate)
  File "<pyshell#446>", line 4, in print_receipt
    num_coffee = int(input(question))
NameError: name 'question' is not defined
def line_total (unit_price, qty):
    total = unit_price * qty
    return total

def format_currency (x):
    formatted_amount = f"${x:,2f}"
    return formatted_amount

def compute_totals(subtotal,tax_rate,tip_percent):
    #calculating the tax, tip, and total
    tax = subtotal * tax_rate
    tip = subtotal * (tip_percent/100)
    total = subtotal + tax + tip
    return tax,tip,total

def print_receipt (total_coffee,total_muffin,tip_percent,tax_rate):
    #add the total_coffee and total_muffin to get the subtotal
    subtotal = total_coffee + total_muffin
    #get the other values
    tax, tip, total = compute_totals(subtotal,tax_rate, tip_percent)
    print("---Receipt---")
    print(num_coffee,"x",item_one,"@ $2.25 = $",total_coffee)
    print(num_muffins,"x",item_two,"@ $2.75 = $",total_muffin)
    print("Tax (8.875$):", tax)
    print("Tip (",tip_percent,"%):",tip)
    print("TOTAL: $",total)
    print("Thank you!")

    


def line_total (unit_price, qty):
    total = unit_price * qty
    return total



def line_total (unit_price, qty):
    total = unit_price * qty
    return total

def format_currency (x):
    formatted_amount = f"${x:,2f}"
    return formatted_amount

def compute_totals(subtotal,tax_rate,tip_percent):
    #calculating the tax, tip, and total
    tax = subtotal * tax_rate
    tip = subtotal * (tip_percent/100)
    total = subtotal + tax + tip
    return tax,tip,total

def print_receipt (total_coffee,total_muffin,tip_percent,tax_rate):
    #add the total_coffee and total_muffin to get the subtotal
    subtotal = total_coffee + total_muffin
    #get the other values
    tax, tip, total = compute_totals(subtotal,tax_rate, tip_percent)
    num_coffee = int(input(question))
    num_muffins = int(input(question_2))
    print("---Receipt---")
    print(num_coffee,"x",item_one,"@ $2.25 = $",total_coffee)
    print(num_muffins,"x",item_two,"@ $2.75 = $",total_muffin)
    print("Tax (8.875$):", tax)
    print("Tip (",tip_percent,"%):",tip)
    print("TOTAL: $",total)
    print("Thank you!")

    
def campus_cafe():
    #print menu
    print("---Campus Cafe---")
    print("Coffee - $2.25")
    print("Muffins - $2.75")
    
    question = "How many coffees?"
    #ask user how many coffees they want
    num_coffee = int(input(question))
    #getting info from user
    
    question_2 = "how many muffins?"
    #askin user how many muffins they want
    
    num_muffins = int(input(question_2))
    #getting user input for how many muffins the want
    
    question_3 = "Enter tip percent"
    #asking for tip amount#
    tip_percent = int(input(question_3))
    #getting tip amount from user#
    
    item_one = "Coffee"
    item_two = "Muffin"
    
    tax_rate = 0.08875
    
    total_coffee = line_total(2.25, num_coffee)
    total_muffin = line_total(2.75, num_muffins)
    subtotal = total_coffee + total_muffin
    
    print_receipt (total_coffee,total_muffin,tip_percent,tax_rate)

    
campus_cafe()
---Campus Cafe---
Coffee - $2.25
Muffins - $2.75
How many coffees?3
how many muffins?2
Enter tip percent10
Traceback (most recent call last):
  File "<pyshell#474>", line 1, in <module>
    campus_cafe()
  File "<pyshell#473>", line 32, in campus_cafe
    print_receipt (total_coffee,total_muffin,tip_percent,tax_rate)
  File "<pyshell#471>", line 6, in print_receipt
    num_coffee = int(input(question))
NameError: name 'question' is not defined

def line_total (unit_price, qty):
    total = unit_price * qty
    return total

def line_total (unit_price, qty):
    total = unit_price * qty
    return total

def compute_totals(subtotal,tax_rate,tip_percent):
    #calculating the tax, tip, and total
    tax = subtotal * tax_rate
    tip = subtotal * (tip_percent/100)
    total = subtotal + tax + tip
    return tax,tip,total

def print_receipt (num_coffee,num_muffins,total_coffee,total_muffin,tip_percent,tax_rate):
    #add the total_coffee and total_muffin to get the subtotal
    subtotal = total_coffee + total_muffin
    #get the other values
    tax, tip, total = compute_totals(subtotal,tax_rate, tip_percent)
    num_coffee = int(input(question))
    num_muffins = int(input(question_2))
    print("---Receipt---")
    print(num_coffee,"x",item_one,"@ $2.25 = $",total_coffee)
    print(num_muffins,"x",item_two,"@ $2.75 = $",total_muffin)
    print("Tax (8.875$):", tax)
    print("Tip (",tip_percent,"%):",tip)
    print("TOTAL: $",total)
    print("Thank you!")

    
def campus_cafe():
    #print menu
    print("---Campus Cafe---")
    print("Coffee - $2.25")
    print("Muffins - $2.75")
    
    question = "How many coffees?"
    #ask user how many coffees they want
    num_coffee = int(input(question))
    #getting info from user
    
    question_2 = "how many muffins?"
    #askin user how many muffins they want
    
    num_muffins = int(input(question_2))
    #getting user input for how many muffins the want
    
    question_3 = "Enter tip percent"
    #asking for tip amount#
    tip_percent = int(input(question_3))
    #getting tip amount from user#
    
    item_one = "Coffee"
    item_two = "Muffin"
    
    tax_rate = 0.08875
    
    total_coffee = line_total(2.25, num_coffee)
    total_muffin = line_total(2.75, num_muffins)
    subtotal = total_coffee + total_muffin
    
    print_receipt (total_coffee,total_muffin,tip_percent,tax_rate)

    
campus_cafe()
---Campus Cafe---
Coffee - $2.25
Muffins - $2.75
How many coffees?3
how many muffins?3
Enter tip percent10
Traceback (most recent call last):
  File "<pyshell#486>", line 1, in <module>
    campus_cafe()
  File "<pyshell#485>", line 32, in campus_cafe
    print_receipt (total_coffee,total_muffin,tip_percent,tax_rate)
TypeError: print_receipt() missing 2 required positional arguments: 'tip_percent' and 'tax_rate'

def line_total (unit_price, qty):
    total = unit_price * qty
    return total

def line_total (unit_price, qty):
    total = unit_price * qty
    return total

def print_receipt (num_coffee,num_muffins,total_coffee,total_muffin,tip_percent,tax_rate):
    #add the total_coffee and total_muffin to get the subtotal
    subtotal = total_coffee + total_muffin
    #get the other values
    tax, tip, total = compute_totals(subtotal,tax_rate, tip_percent)
    num_coffee = int(input(question))
    num_muffins = int(input(question_2))
    print("---Receipt---")
    print(num_coffee,"x",item_one,"@ $2.25 = $",total_coffee)
    print(num_muffins,"x",item_two,"@ $2.75 = $",total_muffin)
    print("Tax (8.875$):", tax)
    print("Tip (",tip_percent,"%):",tip)
    print("TOTAL: $",total)
    print("Thank you!")

    
    #print menu
    print("---Campus Cafe---")
    print("Coffee - $2.25")
    print("Muffins - $2.75")
    
    question = "How many coffees?"
    #ask user how many coffees they want
    num_coffee = int(input(question))
    #getting info from user
    
    question_2 = "how many muffins?"
    #askin user how many muffins they want
    
    num_muffins = int(input(question_2))
    #getting user input for how many muffins the want
    
    question_3 = "Enter tip percent"
    #asking for tip amount#
    tip_percent = int(input(question_3))
    #getting tip amount from user#
    
    item_one = "Coffee"
    item_two = "Muffin"
    
    tax_rate = 0.08875
    
    total_coffee = line_total(2.25, num_coffee)
    total_muffin = line_total(2.75, num_muffins)
    subtotal = total_coffee + total_muffin
    
    print_receipt (num_coffee,mun_muffins,total_coffee,total_muffin,tip_percent,tax_rate)
    
SyntaxError: unexpected indent
#print menu
print("---Campus Cafe---")
print("Coffee - $2.25")
print("Muffins - $2.75")

question = "How many coffees?"
#ask user how many coffees they want
num_coffee = int(input(question))
#getting info from user

question_2 = "how many muffins?"
#askin user how many muffins they want

num_muffins = int(input(question_2))
#getting user input for how many muffins the want

question_3 = "Enter tip percent"
#asking for tip amount#
tip_percent = int(input(question_3))
#getting tip amount from user#

item_one = "Coffee"
item_two = "Muffin"

tax_rate = 0.08875

total_coffee = line_total(2.25, num_coffee)
total_muffin = line_total(2.75, num_muffins)
subtotal = total_coffee + total_muffin

print_receipt (num_coffee,mun_muffins,total_coffee,total_muffin,tip_percent,tax_rate)

def line_total (unit_price, qty):
    total = unit_price * qty
    return total

def line_total (unit_price, qty):
    total = unit_price * qty
    return total

def print_receipt (num_coffee,num_muffins,total_coffee,total_muffin,tip_percent,tax_rate):
    #add the total_coffee and total_muffin to get the subtotal
    subtotal = total_coffee + total_muffin
    #get the other values
    tax, tip, total = compute_totals(subtotal,tax_rate, tip_percent)
    num_coffee = int(input(question))
    num_muffins = int(input(question_2))
    print("---Receipt---")
    print(num_coffee,"x",item_one,"@ $2.25 = $",total_coffee)
    print(num_muffins,"x",item_two,"@ $2.75 = $",total_muffin)
    print("Tax (8.875$):", tax)
    print("Tip (",tip_percent,"%):",tip)
    print("TOTAL: $",total)
    print("Thank you!")

    
def campus_cafe():
    #print menu
    print("---Campus Cafe---")
    print("Coffee - $2.25")
    print("Muffins - $2.75")
    
    question = "How many coffees?"
    #ask user how many coffees they want
    num_coffee = int(input(question))
    #getting info from user
    
    question_2 = "how many muffins?"
    #askin user how many muffins they want
    
    num_muffins = int(input(question_2))
    #getting user input for how many muffins the want
    
    question_3 = "Enter tip percent"
    #asking for tip amount#
    tip_percent = int(input(question_3))
    #getting tip amount from user#
    
    item_one = "Coffee"
    item_two = "Muffin"
    
    tax_rate = 0.08875
    
    total_coffee = line_total(2.25, num_coffee)
    total_muffin = line_total(2.75, num_muffins)
    subtotal = total_coffee + total_muffin
    
    print_receipt (num_coffee,num_muffins,total_coffee,total_muffin,tip_percent,tax_rate)

    
campus_cafe()
---Campus Cafe---
Coffee - $2.25
Muffins - $2.75
How many coffees?3
how many muffins?2
Enter tip percent10
Traceback (most recent call last):
  File "<pyshell#504>", line 1, in <module>
    campus_cafe()
  File "<pyshell#503>", line 32, in campus_cafe
    print_receipt (num_coffee,num_muffins,total_coffee,total_muffin,tip_percent,tax_rate)
  File "<pyshell#501>", line 6, in print_receipt
    num_coffee = int(input(question))
NameError: name 'question' is not defined
def line_total (unit_price, qty):
    total = unit_price * qty
    return total

def line_total (unit_price, qty):
    total = unit_price * qty
    return total

def print_receipt (num_coffee,num_muffins,total_coffee,total_muffin,tip_percent,tax_rate):
    #add the total_coffee and total_muffin to get the subtotal
    subtotal = total_coffee + total_muffin
    #get the other values
    tax, tip, total = compute_totals(subtotal,tax_rate, tip_percent)
    print("---Receipt---")
    print(num_coffee,"x",item_one,"@ $2.25 = $",total_coffee)
    print(num_muffins,"x",item_two,"@ $2.75 = $",total_muffin)
    print("Tax (8.875$):", tax)
    print("Tip (",tip_percent,"%):",tip)
    print("TOTAL: $",total)
    print("Thank you!")

    

def campus_cafe():
    #print menu
    print("---Campus Cafe---")
    print("Coffee - $2.25")
    print("Muffins - $2.75")
    
    question = "How many coffees?"
    #ask user how many coffees they want
    num_coffee = int(input(question))
    #getting info from user
    
    question_2 = "how many muffins?"
    #askin user how many muffins they want
    
    num_muffins = int(input(question_2))
    #getting user input for how many muffins the want
    
    question_3 = "Enter tip percent"
    #asking for tip amount#
    tip_percent = int(input(question_3))
    #getting tip amount from user#
    
    item_one = "Coffee"
    item_two = "Muffin"
    
    tax_rate = 0.08875
    
    total_coffee = line_total(2.25, num_coffee)
    total_muffin = line_total(2.75, num_muffins)
    subtotal = total_coffee + total_muffin
    
    print_receipt (num_coffee,num_muffins,total_coffee,total_muffin,tip_percent,tax_rate)


    
campus_cafe()
---Campus Cafe---
Coffee - $2.25
Muffins - $2.75
How many coffees?3
how many muffins?2
Enter tip percent10
---Receipt---
Traceback (most recent call last):
  File "<pyshell#512>", line 1, in <module>
    campus_cafe()
  File "<pyshell#511>", line 32, in campus_cafe
    print_receipt (num_coffee,num_muffins,total_coffee,total_muffin,tip_percent,tax_rate)
  File "<pyshell#510>", line 7, in print_receipt
    print(num_coffee,"x",item_one,"@ $2.25 = $",total_coffee)
NameError: name 'item_one' is not defined
def line_total (unit_price, qty):
    total = unit_price * qty
    return total

def line_total (unit_price, qty):
    total = unit_price * qty
    return total

def compute_totals(subtotal,tax_rate,tip_percent):
    #calculating the tax, tip, and total
    tax = subtotal * tax_rate
    tip = subtotal * (tip_percent/100)
    total = subtotal + tax + tip
    return tax,tip,total

def print_receipt (num_coffee,num_muffins,total_coffee,total_muffin,tip_percent,tax_rate):
    #add the total_coffee and total_muffin to get the subtotal
    subtotal = total_coffee + total_muffin
    #get the other values
    tax, tip, total = compute_totals(subtotal,tax_rate, tip_percent)
    print("---Receipt---")
    print(num_coffee,"x Coffee @ $2.25 = $",total_coffee)
    print(num_muffins,"x Muffin @ $2.75 = $",total_muffin)
    print("Tax (8.875$):", tax)
    print("Tip (",tip_percent,"%):",tip)
    print("TOTAL: $",total)
    print("Thank you!")

    
def campus_cafe():
    #print menu
    print("---Campus Cafe---")
    print("Coffee - $2.25")
    print("Muffins - $2.75")
    
    question = "How many coffees?"
    #ask user how many coffees they want
    num_coffee = int(input(question))
    #getting info from user
    
    question_2 = "how many muffins?"
    #askin user how many muffins they want
    
    num_muffins = int(input(question_2))
    #getting user input for how many muffins the want
    
    question_3 = "Enter tip percent"
    #asking for tip amount#
    tip_percent = int(input(question_3))
    #getting tip amount from user#
    
    tax_rate = 0.08875
    
    total_coffee = line_total(2.25, num_coffee)
    total_muffin = line_total(2.75, num_muffins)
    subtotal = total_coffee + total_muffin
    
    print_receipt (num_coffee,num_muffins,total_coffee,total_muffin,tip_percent,tax_rate)

    
campus_cafe()
---Campus Cafe---
Coffee - $2.25
Muffins - $2.75
How many coffees?3
how many muffins?2
Enter tip percent10
---Receipt---
3 x Coffee @ $2.25 = $ 6.75
2 x Muffin @ $2.75 = $ 5.5
Tax (8.875$): 1.0871875
Tip ( 10 %): 1.225
TOTAL: $ 14.5621875
Thank you!

"""
Rachel Feuchtwanger
Create cashier program for campus cafe
display fixed menu
accept quantities for each item
calculate totals
    tip
    tax
    subtotal
    total
"""
'\nRachel Feuchtwanger\nCreate cashier program for campus cafe\ndisplay fixed menu\naccept quantities for each item\ncalculate totals\n    tip\n    tax\n    subtotal\n    total\n'

def line_total (unit_price, qty):
    total = unit_price * qty
    return total

def format_currency (x):
    formatted_amount = f"${x:,2f}"
    return formatted_amount

def compute_totals(subtotal,tax_rate,tip_percent):
    #calculating the tax, tip, and total
    tax = subtotal * tax_rate
    tip = subtotal * (tip_percent/100)
    total = subtotal + tax + tip
    return tax,tip,total

def print_receipt (num_coffee,num_muffins,total_coffee,total_muffin,tip_percent,tax_rate):
    #add the total_coffee and total_muffin to get the subtotal
    subtotal = total_coffee + total_muffin
    #get the other values
    tax, tip, total = compute_totals(subtotal,tax_rate, tip_percent)
    print("---Receipt---")
    print(num_coffee,"x Coffee @ $2.25 = $",total_coffee)
    print(num_muffins,"x Muffin @ $2.75 = $",total_muffin)
    print("Tax (8.875$):", tax)
    print("Tip (",tip_percent,"%):",tip)
    print("TOTAL: $",total)
    print("Thank you!")

    

def line_total (unit_price, qty):
    #getting totals fr each item
    total = unit_price * qty
    return total

def format_currency (x):
    #formattingthe currency amounts
    formatted_amount = f"${x:,2f}"
    return formatted_amount

def compute_totals(subtotal,tax_rate,tip_percent):
    #calculating the tax, tip, and total
    tax = subtotal * tax_rate
    tip = subtotal * (tip_percent/100)
    total = subtotal + tax + tip
    return tax,tip,total

def print_receipt (num_coffee,num_muffins,total_coffee,total_muffin,tip_percent,tax_rate):
    #add the total_coffee and total_muffin to get the subtotal
    subtotal = total_coffee + total_muffin
    #get the other values
    tax, tip, total = compute_totals(subtotal,tax_rate, tip_percent)
    print("---Receipt---")
    print(num_coffee,"x Coffee @ $2.25 = $",total_coffee)
    print(num_muffins,"x Muffin @ $2.75 = $",total_muffin)
    print("Tax (8.875%):", tax)
    print("Tip (",tip_percent,"%):",tip)
    print("TOTAL: $",total)
    print("Thank you!")

    
def campus_cafe():
    #print menu
    print("---Campus Cafe---")
    print("Coffee - $2.25")
    print("Muffins - $2.75")
    
    question = "How many coffees?"
    #ask user how many coffees they want
    num_coffee = int(input(question))
    #getting info from user
    
    question_2 = "how many muffins?"
    #askin user how many muffins they want
    
    num_muffins = int(input(question_2))
    #getting user input for how many muffins the want
    
    question_3 = "Enter tip percent"
    #asking for tip amount#
    tip_percent = int(input(question_3))
    #getting tip amount from user#
    
    tax_rate = 0.08875
    
    total_coffee = line_total(2.25, num_coffee)
    total_muffin = line_total(2.75, num_muffins)
    subtotal = total_coffee + total_muffin
    
    print_receipt (num_coffee,num_muffins,total_coffee,total_muffin,tip_percent,tax_rate)

campus_cafe()
---Campus Cafe---
Coffee - $2.25
Muffins - $2.75
How many coffees?3
how many muffins?2
Enter tip percent15
---Receipt---
3 x Coffee @ $2.25 = $ 6.75
2 x Muffin @ $2.75 = $ 5.5
Tax (8.875%): 1.0871875
Tip ( 15 %): 1.8375
TOTAL: $ 15.174687500000001
Thank you!

def line_total (unit_price, qty):
    #getting totals fr each item
    total = unit_price * qty
    return total

def format_currency (x):
    #formattingthe currency amounts
    formatted_amount = f"${x:,2f}"
    return formatted_amount

def compute_totals(subtotal,tax_rate,tip_percent):
    #calculating the tax, tip, and total
    tax = subtotal * tax_rate
    tip = subtotal * (tip_percent/100)
    total = subtotal + tax + tip
    format_currency(x)
    return tax,tip,total

def print_receipt (num_coffee,num_muffins,total_coffee,total_muffin,tip_percent,tax_rate):
    #add the total_coffee and total_muffin to get the subtotal
    subtotal = total_coffee + total_muffin
    #get the other values
    tax, tip, total = compute_totals(subtotal,tax_rate, tip_percent)
    print("---Receipt---")
    print(num_coffee,"x Coffee @ $2.25 = $",total_coffee)
    print(num_muffins,"x Muffin @ $2.75 = $",total_muffin)
    print("Tax (8.875%):", tax)
    print("Tip (",tip_percent,"%):",tip)
    print("TOTAL: $",total)
    print("Thank you!")

    
def campus_cafe():
    #print menu
    print("---Campus Cafe---")
    print("Coffee - $2.25")
    print("Muffins - $2.75")
    
    question = "How many coffees?"
    #ask user how many coffees they want
    num_coffee = int(input(question))
    #getting info from user
    
    question_2 = "how many muffins?"
    #askin user how many muffins they want
    
    num_muffins = int(input(question_2))
    #getting user input for how many muffins the want
    
    question_3 = "Enter tip percent"
    #asking for tip amount#
    tip_percent = int(input(question_3))
    #getting tip amount from user#
    
    tax_rate = 0.08875
    
    total_coffee = line_total(2.25, num_coffee)
    total_muffin = line_total(2.75, num_muffins)
    subtotal = total_coffee + total_muffin
    
    print_receipt (num_coffee,num_muffins,total_coffee,total_muffin,tip_percent,tax_rate)

campus_cafe()
---Campus Cafe---
Coffee - $2.25
Muffins - $2.75
How many coffees?3
how many muffins?2
Enter tip percent10
Traceback (most recent call last):
  File "<pyshell#565>", line 1, in <module>
    campus_cafe()
  File "<pyshell#564>", line 29, in campus_cafe
    print_receipt (num_coffee,num_muffins,total_coffee,total_muffin,tip_percent,tax_rate)
  File "<pyshell#563>", line 5, in print_receipt
    tax, tip, total = compute_totals(subtotal,tax_rate, tip_percent)
  File "<pyshell#561>", line 6, in compute_totals
    format_currency(x)
NameError: name 'x' is not defined
"""
Rachel Feuchtwanger
Create cashier program for campus cafe
display fixed menu
accept quantities for each item
calculate totals
    tip
    tax
    subtotal
    total
"""
'\nRachel Feuchtwanger\nCreate cashier program for campus cafe\ndisplay fixed menu\naccept quantities for each item\ncalculate totals\n    tip\n    tax\n    subtotal\n    total\n'
def line_total (unit_price, qty):
    #getting totals fr each item
    total = unit_price * qty
    return total

def format_currency (x):
    #formattingthe currency amounts
    formatted_amount = f"${x:,2f}"
    return formatted_amount

def compute_totals(subtotal,tax_rate,tip_percent):
    #calculating the tax, tip, and total
    tax = subtotal * tax_rate
    tip = subtotal * (tip_percent/100)
    total = subtotal + tax + tip
    format_currency(tax,tip,total)
    return tax,tip,total

def print_receipt (num_coffee,num_muffins,total_coffee,total_muffin,tip_percent,tax_rate):
    #add the total_coffee and total_muffin to get the subtotal
    subtotal = total_coffee + total_muffin
    #get the other values
    tax, tip, total = compute_totals(subtotal,tax_rate, tip_percent)
    print("---Receipt---")
    print(num_coffee,"x Coffee @ $2.25 = $",total_coffee)
    print(num_muffins,"x Muffin @ $2.75 = $",total_muffin)
    print("Tax (8.875%):", tax)
    print("Tip (",tip_percent,"%):",tip)
    print("TOTAL: $",total)
    print("Thank you!")

    
def campus_cafe():
    #print menu
    print("---Campus Cafe---")
    print("Coffee - $2.25")
    print("Muffins - $2.75")
    
    question = "How many coffees?"
    #ask user how many coffees they want
    num_coffee = int(input(question))
    #getting info from user
    
    question_2 = "how many muffins?"
    #askin user how many muffins they want
    
    num_muffins = int(input(question_2))
    #getting user input for how many muffins the want
    
    question_3 = "Enter tip percent"
    #asking for tip amount#
    tip_percent = int(input(question_3))
    #getting tip amount from user#
    
    tax_rate = 0.08875
    
    total_coffee = line_total(2.25, num_coffee)
    total_muffin = line_total(2.75, num_muffins)
    subtotal = total_coffee + total_muffin
    
    print_receipt (num_coffee,num_muffins,total_coffee,total_muffin,tip_percent,tax_rate)


campus_cafe()
---Campus Cafe---
Coffee - $2.25
Muffins - $2.75
How many coffees?3
how many muffins?2
Enter tip percent15
Traceback (most recent call last):
  File "<pyshell#577>", line 1, in <module>
    campus_cafe()
  File "<pyshell#575>", line 29, in campus_cafe
    print_receipt (num_coffee,num_muffins,total_coffee,total_muffin,tip_percent,tax_rate)
  File "<pyshell#574>", line 5, in print_receipt
    tax, tip, total = compute_totals(subtotal,tax_rate, tip_percent)
  File "<pyshell#572>", line 6, in compute_totals
    format_currency(tax,tip,total)
TypeError: format_currency() takes 1 positional argument but 3 were given
def line_total (unit_price, qty):
    #getting totals fr each item
    total = unit_price * qty
    return total

def format_currency (x):
    #formattingthe currency amounts
    formatted_amount = f"${x:,2f}"
    return formatted_amount

def compute_totals(subtotal,tax_rate,tip_percent):
    #calculating the tax, tip, and total
    tax = subtotal * tax_rate
    tip = subtotal * (tip_percent/100)
    total = subtotal + tax + tip
    format_currency(tax)
    format_currency(tip)
    format_currency(total)
    return tax,tip,total

def print_receipt (num_coffee,num_muffins,total_coffee,total_muffin,tip_percent,tax_rate):
    #add the total_coffee and total_muffin to get the subtotal
    subtotal = total_coffee + total_muffin
    #get the other values
    tax, tip, total = compute_totals(subtotal,tax_rate, tip_percent)
    print("---Receipt---")
    print(num_coffee,"x Coffee @ $2.25 = $",total_coffee)
    print(num_muffins,"x Muffin @ $2.75 = $",total_muffin)
    print("Tax (8.875%):", tax)
    print("Tip (",tip_percent,"%):",tip)
    print("TOTAL: $",total)
    print("Thank you!")

    
def campus_cafe():
    #print menu
    print("---Campus Cafe---")
    print("Coffee - $2.25")
    print("Muffins - $2.75")
    
    question = "How many coffees?"
    #ask user how many coffees they want
    num_coffee = int(input(question))
    #getting info from user
    
    question_2 = "how many muffins?"
    #askin user how many muffins they want
    
    num_muffins = int(input(question_2))
    #getting user input for how many muffins the want
    
    question_3 = "Enter tip percent"
    #asking for tip amount#
    tip_percent = int(input(question_3))
    #getting tip amount from user#
    
    tax_rate = 0.08875
    
    total_coffee = line_total(2.25, num_coffee)
    total_muffin = line_total(2.75, num_muffins)
    subtotal = total_coffee + total_muffin
    
    print_receipt (num_coffee,num_muffins,total_coffee,total_muffin,tip_percent,tax_rate)

    
campus_cafe()
---Campus Cafe---
Coffee - $2.25
Muffins - $2.75
How many coffees?3
how many muffins?2
Enter tip percent10
Traceback (most recent call last):
  File "<pyshell#588>", line 1, in <module>
    campus_cafe()
  File "<pyshell#587>", line 29, in campus_cafe
    print_receipt (num_coffee,num_muffins,total_coffee,total_muffin,tip_percent,tax_rate)
  File "<pyshell#585>", line 5, in print_receipt
    tax, tip, total = compute_totals(subtotal,tax_rate, tip_percent)
  File "<pyshell#583>", line 6, in compute_totals
    format_currency(tax)
  File "<pyshell#581>", line 3, in format_currency
    formatted_amount = f"${x:,2f}"
ValueError: Invalid format specifier ',2f' for object of type 'float'
"""
Rachel Feuchtwanger
Create cashier program for campus cafe
display fixed menu
accept quantities for each item
calculate totals
    tip
    tax
    subtotal
    total
"""
'\nRachel Feuchtwanger\nCreate cashier program for campus cafe\ndisplay fixed menu\naccept quantities for each item\ncalculate totals\n    tip\n    tax\n    subtotal\n    total\n'
def line_total (unit_price, qty):
    #getting totals fr each item
    total = unit_price * qty
    return total

def format_currency (x):
    #formattingthe currency amounts
    formatted_amount = f"${x:,.2f}"
    return formatted_amount

def compute_totals(subtotal,tax_rate,tip_percent):
    #calculating the tax, tip, and total
    tax = subtotal * tax_rate
    tip = subtotal * (tip_percent/100)
    total = subtotal + tax + tip
    format_currency(tax)
    format_currency(tip)
    format_currency(total)
    return tax,tip,total

def print_receipt (num_coffee,num_muffins,total_coffee,total_muffin,tip_percent,tax_rate):
    #add the total_coffee and total_muffin to get the subtotal
    subtotal = total_coffee + total_muffin
    #get the other values
    tax, tip, total = compute_totals(subtotal,tax_rate, tip_percent)
    print("---Receipt---")
    print(num_coffee,"x Coffee @ $2.25 = $",total_coffee)
    print(num_muffins,"x Muffin @ $2.75 = $",total_muffin)
    print("Tax (8.875%):", tax)
    print("Tip (",tip_percent,"%):",tip)
    print("TOTAL: $",total)
    print("Thank you!")

    
def campus_cafe():
    #print menu
    print("---Campus Cafe---")
    print("Coffee - $2.25")
    print("Muffins - $2.75")
    
    question = "How many coffees?"
    #ask user how many coffees they want
    num_coffee = int(input(question))
    #getting info from user
    
    question_2 = "how many muffins?"
    #askin user how many muffins they want
    
    num_muffins = int(input(question_2))
    #getting user input for how many muffins the want
    
    question_3 = "Enter tip percent"
    #asking for tip amount#
    tip_percent = int(input(question_3))
    #getting tip amount from user#
    
    tax_rate = 0.08875
    
    total_coffee = line_total(2.25, num_coffee)
    total_muffin = line_total(2.75, num_muffins)
    subtotal = total_coffee + total_muffin
    
    print_receipt (num_coffee,num_muffins,total_coffee,total_muffin,tip_percent,tax_rate)

    
campus_cafe()
---Campus Cafe---
Coffee - $2.25
Muffins - $2.75
How many coffees?3
how many muffins?2
Enter tip percent10
---Receipt---
3 x Coffee @ $2.25 = $ 6.75
2 x Muffin @ $2.75 = $ 5.5
Tax (8.875%): 1.0871875
Tip ( 10 %): 1.225
TOTAL: $ 14.5621875
Thank you!

"""
Rachel Feuchtwanger
Create cashier program for campus cafe
display fixed menu
accept quantities for each item
calculate totals
    tip
    tax
    subtotal
    total
"""
'\nRachel Feuchtwanger\nCreate cashier program for campus cafe\ndisplay fixed menu\naccept quantities for each item\ncalculate totals\n    tip\n    tax\n    subtotal\n    total\n'
def format_currency (x):
    #formattingthe currency amounts
    formatted_amount = f"${x:,.2f}"
    return formatted_amount

def line_total (unit_price, qty):
    #getting totals fr each item
    total = unit_price * qty
    return total

def compute_totals(subtotal,tax_rate,tip_percent):
    #calculating the tax, tip, and total
    tax = subtotal * tax_rate
    tip = subtotal * (tip_percent/100)
    total = subtotal + tax + tip
    format_currency(tax)
    format_currency(tip)
    format_currency(total)
    return tax,tip,total

def print_receipt (num_coffee,num_muffins,total_coffee,total_muffin,tip_percent,tax_rate):
    #add the total_coffee and total_muffin to get the subtotal
    subtotal = total_coffee + total_muffin
    #get the other values
    tax, tip, total = compute_totals(subtotal,tax_rate, tip_percent)
    print("---Receipt---")
    print(num_coffee,"x Coffee @ $2.25 = $",total_coffee)
    print(num_muffins,"x Muffin @ $2.75 = $",total_muffin)
    print("Tax (8.875%):", tax)
    print("Tip (",tip_percent,"%):",tip)
    print("TOTAL: $",total)
    print("Thank you!")

    
def campus_cafe():
    #print menu
    print("---Campus Cafe---")
    print("Coffee - $2.25")
    print("Muffins - $2.75")
    
    question = "How many coffees?"
    #ask user how many coffees they want
    num_coffee = int(input(question))
    #getting info from user
    
    question_2 = "how many muffins?"
    #askin user how many muffins they want
    
    num_muffins = int(input(question_2))
    #getting user input for how many muffins the want
    
    question_3 = "Enter tip percent"
    #asking for tip amount#
    tip_percent = int(input(question_3))
    #getting tip amount from user#
    
    tax_rate = 0.08875
    
    total_coffee = line_total(2.25, num_coffee)
    total_muffin = line_total(2.75, num_muffins)
    subtotal = total_coffee + total_muffin
    
    print_receipt (num_coffee,num_muffins,total_coffee,total_muffin,tip_percent,tax_rate)

    
campus_cafe()
---Campus Cafe---
Coffee - $2.25
Muffins - $2.75
How many coffees?3
how many muffins?2
Enter tip percent10
---Receipt---
3 x Coffee @ $2.25 = $ 6.75
2 x Muffin @ $2.75 = $ 5.5
Tax (8.875%): 1.0871875
Tip ( 10 %): 1.225
TOTAL: $ 14.5621875
Thank you!


"""
Rachel Feuchtwanger
Create cashier program for campus cafe
display fixed menu
accept quantities for each item
calculate totals
    tip
    tax
    subtotal
    total
"""
'\nRachel Feuchtwanger\nCreate cashier program for campus cafe\ndisplay fixed menu\naccept quantities for each item\ncalculate totals\n    tip\n    tax\n    subtotal\n    total\n'

def line_total (unit_price, qty):
    #getting totals fr each item
    total = unit_price * qty
    return total

def format_currency (x):
    #formattingthe currency amounts
    formatted_amount = f"${x:.2f}"
    return formatted_amount

def compute_totals(subtotal,tax_rate,tip_percent):
    #calculating the tax, tip, and total
    tax = subtotal * tax_rate
    tip = subtotal * (tip_percent/100)
    total = subtotal + tax + tip
    format_currency(tax)
    format_currency(tip)
    format_currency(total)
    return tax,tip,total

def print_receipt (num_coffee,num_muffins,total_coffee,total_muffin,tip_percent,tax_rate):
    #add the total_coffee and total_muffin to get the subtotal
    subtotal = total_coffee + total_muffin
    #get the other values
    tax, tip, total = compute_totals(subtotal,tax_rate, tip_percent)
    print("---Receipt---")
    print(num_coffee,"x Coffee @ $2.25 = $",total_coffee)
    print(num_muffins,"x Muffin @ $2.75 = $",total_muffin)
    print("Tax (8.875%):", tax)
    print("Tip (",tip_percent,"%):",tip)
    print("TOTAL: $",total)
    print("Thank you!")

    
def campus_cafe():
    #print menu
    print("---Campus Cafe---")
    print("Coffee - $2.25")
    print("Muffins - $2.75")
    
    question = "How many coffees?"
    #ask user how many coffees they want
    num_coffee = int(input(question))
    #getting info from user
    
    question_2 = "how many muffins?"
    #askin user how many muffins they want
    
    num_muffins = int(input(question_2))
    #getting user input for how many muffins the want
    
    question_3 = "Enter tip percent"
    #asking for tip amount#
    tip_percent = int(input(question_3))
    #getting tip amount from user#
    
    tax_rate = 0.08875
    
    total_coffee = line_total(2.25, num_coffee)
    total_muffin = line_total(2.75, num_muffins)
    subtotal = total_coffee + total_muffin
    
    print_receipt (num_coffee,num_muffins,total_coffee,total_muffin,tip_percent,tax_rate)

campus_cafe()
---Campus Cafe---
Coffee - $2.25
Muffins - $2.75
How many coffees?3
how many muffins?2
Enter tip percent10
---Receipt---
3 x Coffee @ $2.25 = $ 6.75
2 x Muffin @ $2.75 = $ 5.5
Tax (8.875%): 1.0871875
Tip ( 10 %): 1.225
TOTAL: $ 14.5621875
Thank you!

"""
Rachel Feuchtwanger
Create cashier program for campus cafe
display fixed menu
accept quantities for each item
calculate totals
    tip
    tax
    subtotal
    total
"""
'\nRachel Feuchtwanger\nCreate cashier program for campus cafe\ndisplay fixed menu\naccept quantities for each item\ncalculate totals\n    tip\n    tax\n    subtotal\n    total\n'

def line_total (unit_price, qty):
    #getting totals fr each item
    total = unit_price * qty
    return total

def format_currency (x):
    #formattingthe currency amounts
    formatted_amount = f"${x:.2f}"
    return formatted_amount

def compute_totals(subtotal,tax_rate,tip_percent):
    #calculating the tax, tip, and total
    tax = subtotal * tax_rate
    tip = subtotal * (tip_percent/100)
    total = subtotal + tax + tip
    return tax,tip,total

def print_receipt (num_coffee,num_muffins,total_coffee,total_muffin,tip_percent,tax_rate):
    #add the total_coffee and total_muffin to get the subtotal
    subtotal = total_coffee + total_muffin
    #get the other values
    tax, tip, total = compute_totals(subtotal,tax_rate, tip_percent)
    print("---Receipt---")
    print(num_coffee,"x Coffee @ $2.25 = ",format_currency(total_coffee))
    print(num_muffins,"x Muffin @ $2.75 =",format_currency(total_muffin))
    print("Tax (8.875%):",format_currency(tax))
    print("Tip (",tip_percent,"%):," format_currency(tip))
    print("TOTAL:",format_currency(total))
    print("Thank you!")
    
SyntaxError: invalid syntax. Perhaps you forgot a comma?
def print_receipt (num_coffee,num_muffins,total_coffee,total_muffin,tip_percent,tax_rate):
    #add the total_coffee and total_muffin to get the subtotal
    subtotal = total_coffee + total_muffin
    #get the other values
    tax, tip, total = compute_totals(subtotal,tax_rate, tip_percent)
    print("---Receipt---")
    print(num_coffee,"x Coffee @ $2.25 = ",format_currency(total_coffee))
    print(num_muffins,"x Muffin @ $2.75 =",format_currency(total_muffin))
    print("Tax (8.875%):",format_currency(tax))
    print("Tip (",tip_percent,"%):," format_currency(tip))
    print("TOTAL:",format_currency(total))
    print("Thank you!")
def print_receipt (num_coffee,num_muffins,total_coffee,total_muffin,tip_percent,tax_rate):
    #add the total_coffee and total_muffin to get the subtotal
    subtotal = total_coffee + total_muffin
    #get the other values
    tax, tip, total = compute_totals(subtotal,tax_rate, tip_percent)
    print("---Receipt---")
    print(num_coffee,"x Coffee @ $2.25 = ",format_currency(total_coffee))
    print(num_muffins,"x Muffin @ $2.75 =",format_currency(total_muffin))
    print("Tax (8.875%):",format_currency(tax))
    print("Tip (",tip_percent,"%):", format_currency(tip))
    print("TOTAL:",format_currency(total))
    print("Thank you!")

    
def campus_cafe():
    #print menu
    print("---Campus Cafe---")
    print("Coffee - $2.25")
    print("Muffins - $2.75")
    
    question = "How many coffees?"
    #ask user how many coffees they want
    num_coffee = int(input(question))
    #getting info from user
    
    question_2 = "how many muffins?"
    #askin user how many muffins they want
    
    num_muffins = int(input(question_2))
    #getting user input for how many muffins the want
    
    question_3 = "Enter tip percent"
    #asking for tip amount#
    tip_percent = int(input(question_3))
    #getting tip amount from user#
    
    tax_rate = 0.08875
    
    total_coffee = line_total(2.25, num_coffee)
    total_muffin = line_total(2.75, num_muffins)
    subtotal = total_coffee + total_muffin
    
    print_receipt (num_coffee,num_muffins,total_coffee,total_muffin,tip_percent,tax_rate)


campus_cafe()
---Campus Cafe---
Coffee - $2.25
Muffins - $2.75
How many coffees?2
how many muffins?3
Enter tip percent10
---Receipt---
2 x Coffee @ $2.25 =  $4.50
3 x Muffin @ $2.75 = $8.25
Tax (8.875%): $1.13
Tip ( 10 %): $1.28
TOTAL: $15.16
Thank you!

"""
Rachel Feuchtwanger
Create cashier program for campus cafe
display fixed menu
accept quantities for each item
calculate totals
    tip
    tax
    subtotal
    total
"""
'\nRachel Feuchtwanger\nCreate cashier program for campus cafe\ndisplay fixed menu\naccept quantities for each item\ncalculate totals\n    tip\n    tax\n    subtotal\n    total\n'

def line_total (unit_price, qty):
    #getting totals fr each item
    total = unit_price * qty
    return total

def format_currency (x):
    #formattingthe currency amounts
    formatted_amount = f"${x:.2f}"
    return formatted_amount

def compute_totals(subtotal,tax_rate,tip_percent):
    #calculating the tax, tip, and total
    tax = subtotal * tax_rate
    tip = subtotal * (tip_percent/100)
    total = subtotal + tax + tip
    return tax,tip,total

def print_receipt (num_coffee,num_muffins,total_coffee,total_muffin,tip_percent,tax_rate):
    #add the total_coffee and total_muffin to get the subtotal
    subtotal = total_coffee + total_muffin
    #get the other values
    tax, tip, total = compute_totals(subtotal,tax_rate, tip_percent)
    print("---Receipt---")
    print(num_coffee,"x Coffee @ $2.25 = ",format_currency(total_coffee))
    print(num_muffins,"x Muffin @ $2.75 =",format_currency(total_muffin))
    print("Subtotal:",format_currency(subtotal))
...     print("Tax (8.875%):",format_currency(tax))
...     print("Tip (",tip_percent,"%):", format_currency(tip))
...     print("TOTAL:",format_currency(total))
...     print("Thank you!")
... 
...     
>>> def campus_cafe():
...     #print menu
...     print("---Campus Cafe---")
...     print("Coffee - $2.25")
...     print("Muffins - $2.75")
...     
...     question = "How many coffees?"
...     #ask user how many coffees they want
...     num_coffee = int(input(question))
...     #getting info from user
...     
...     question_2 = "how many muffins?"
...     #askin user how many muffins they want
...     
...     num_muffins = int(input(question_2))
...     #getting user input for how many muffins the want
...     
...     question_3 = "Enter tip percent"
...     #asking for tip amount#
...     tip_percent = int(input(question_3))
...     #getting tip amount from user#
...     
...     tax_rate = 0.08875
...     
...     total_coffee = line_total(2.25, num_coffee)
...     total_muffin = line_total(2.75, num_muffins)
...     subtotal = total_coffee + total_muffin
...     
...     print_receipt (num_coffee,num_muffins,total_coffee,total_muffin,tip_percent,tax_rate)
... 
...     
>>> campus_cafe()
---Campus Cafe---
Coffee - $2.25
Muffins - $2.75
How many coffees?3
how many muffins?2
Enter tip percent10
---Receipt---
3 x Coffee @ $2.25 =  $6.75
2 x Muffin @ $2.75 = $5.50
Subtotal: $12.25
Tax (8.875%): $1.09
Tip ( 10 %): $1.23
TOTAL: $14.56
Thank you!
