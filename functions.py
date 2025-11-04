# def add(a: float, b: float) -> float: 
#   print(f'Adding: {a} + {b}')
#   return a + b 
# print(add(a=10, b=15))

# def greet(name: str, greeting: str ='Hi') -> None:
#   print(f'{greeting}, {name}!')

#   greet(name='Bob', greeting='Ciao')
#   greet('James')
#   greet('Bob')

#   def func() -> None:
#     print('Hello')

#     func()
#     func()
#     func()

# from datetime import datetime

# print('This is the current date and time:')
# print(datetime.now())

# def add(a: int, b: int) -> None:
#   return a + b
# print(add(25, 25))

# def happy_birth(name: str):
#   print(f'Happy birthday to you {name}')
#   print('You are old!')
#   print('happy birthday to you')

# def thank_you():
#   print('Thank you!')
#   print('Thank you!')
#   print('Thank you!')

# happy_birth(name= 'Gatluak')
# thank_you()

# def display_invoice(username, amount: int, due_date):
#   print(f'Hello {username}')
#   print(f'Your bill fo ${amount:.2f} is due: {due_date}')

# display_invoice(username='Brocode', amount= 44.000, due_date='01/10')

# def add(x, y):
#   z = x + y
#   return z

# def subtract(x, y):
#   z = x - y
#   return z


# def multiply(x, y):
#   z = x * y
#   return z


# def divide(x, y):
#   z = x / y
#   return z


# print(add(2, 4))
# print(subtract(2, 4))


def create_name(first: str, last: str):
  first = first.capitalize()
  last = last.capitalize()
  return first + ' ' + last

full_name = create_name(first='goi', last='naath')

print(full_name)