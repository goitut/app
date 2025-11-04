bot_name: str = 'Bob'
print(f"Hello! I\'m {bot_name}! How can I help help you today")

while True:
  user_input: str = input('You: ').lower()

  if user_input in ['hi', 'hello']:
    print(f'{bot_name}: Hi there! How can I hepl you?')
  elif user_input in ['bye', 'see you']:
    print(f'{bot_name}: Goodbye! Have a great day!')
  elif user_input in ['+', 'add', '/', 'subtract']:
    print(f'{bot_name}: Sure! let\'s do some additional or subtraction! Please enter two numbers')
    try:
      num1: float = float(input('First number: '))
      num2: float = float(input('Second number: '))
      print(f'{bot_name}: The sum is {num1 + num1}')
    except ValueError:
      print(f'{bot_name}: Opps! That doesn\'t seem like a valid number. Try again')
      num1: float = float(input('First number: '))
      num2: float = float(input('Second number: '))
      print(f'{bot_name}: The difference is {num1 / num1}')
    except ValueError:
      print(f'{bot_name}: Opps! That doesn\'t seem like a valid number. Try again')
  else:
    print(f'{bot_name}: I\'m sorry, I don\' understand that. Please try again')