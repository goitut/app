# while True:
#   user_input: str = input ("You: ")

#   if user_input == "hello":
#     print("Bot: Hello!")
#   elif user_input == "how are you?":
#     print("Bot: Good, how about you?")
#   elif user_input == "Yoo":
#     print("Yooo, my guy")
#   else:
#     print("Bot: Sorry, I did not understand that.")

# ############################################

# age = int(input('Enter your age: '))

# if age == 18:
#   print(f'You are now signed up!')
# elif age <= 17:
#   print(f'Please wait little one')
# else:
#   print(f'come back next year Jr')

# name = str(input('Guess my name pleaese '))

# if name == 'John':
#   print(f"How did you guest my name?")
# else:
#   print(f'Sorry, wrong person gal')

# ###################################################

# resonse = input("Would you like to party tonight (Y/N): ")

# if resonse == "Y":
#   print(f'Please go as you wish ma guy')
# elif resonse == "N":
#   print(f"I don't even want to  go in the first place thou")
# else:
#   print(f"Nope, you ain't goin' no where boi")

# #############################

# name = input("Enter your name :")

# if name == "":
#   print("You did not type in your name bastard")
# else:
#   print(f"Hello {name}")

# ############################

# you_are_a_student_here = False

# if you_are_a_student_here:
#   print("Please go to you class")
# else:
#   print("Provide your school ID or No access for you")

# ############################################

# astr = 'Hello You'
# try:
#   istr =int(astr)
# except:
#   istr = -1

# print(f'First', istr)

# astr = '123'
# try:
#   istr = int(astr)
# except:
#   istr = -1

# print(f'Second', istr)

# ########################
rawstr = input('Enter a number: ')
try:
  ival = int(rawstr)
except:
  ival = -1

if ival > 0:
  print('Nice work')
else:
  print('Not a number')
  