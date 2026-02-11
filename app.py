# Save this as checker.py
while True:
    user_input = input("Enter a number (or type 'exit' to quit): ")
    
    if user_input.lower() == 'exit':
        break
        
    try:
        number = int(user_input)
        if number % 2 == 0:
            print(f"--> {number} is EVEN")
        else:
            print(f"--> {number} is ODD")
    except ValueError:
        print("Please enter a valid whole number.")