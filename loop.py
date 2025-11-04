# For loop

# for i in range(3):
#   print('Hello')

# names: list[str] = ['Agnetha', 'Bjorn', 'Benny', 'Anni-Frid']

# for name in names:
#   print(f'Hello, {name}')
  

  # While loop

# while True:
#     print('Hello')

# i: int = 0
# while i < 3:
#   print(i)
#   i += 1

# a: int = 2
# b: int = 2

# print(a > b)
# print(a >= b)
# print(a != b)

# name = input('Enter your name ')

# while name == '' :
#   print('I said enter your name')
#   # name = input('Enter your name ')
# print(f'Hello, {name}')

# age = int(input('Enter your age ')) 

# while age <0:
#   print('Age can/t be negative')
#   age = int(input('Enter your age ')) 
#   print(f'Finally, you are {age} years old')












# money = int(input('Enter the right amount of the money I need '))

# while money <= 10000:
#   print('More please')
#   money = int(input('Enter the right amount of the money I need '))
#   print(f'Yes, {money} is the right amount I wanted')

# food = input('Enter a food you like (q to quit): ')

# while not food == 'q':
#   print(f'You like {food}')
#   food = input('Enter another food you like (q to quit): ')

# print('Bye')










# num = int(input("Enter a # between 1 - 10: "))

# while num < 1 or num > 10:
#   print(f"{num} is not valid")
#   num = int(input("Enter a # between 1 - 10: "))
# print(f"Your number is {num}")

# largest_so_far = -1
# print(f"Before, {largest_so_far}")
# for the_num in [9, 41, 12, 3, 74, 15]  :
#   if the_num > largest_so_far : largest_so_far = the_num
#   print(largest_so_far, the_num)
# print(f'After, {largest_so_far}')

total = 0
for iterate in [3, 41, 12, 9, 74, 15]:
  total = total + iterate
print(f'Total, {total}')
