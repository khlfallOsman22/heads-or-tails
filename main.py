import random

# Display the welcome message and explain the available methods
print("""
welcome to Heads or Tails Game Project
you have tow choose:
1.random.randint.
2.random.random.
""")

# Get the user's method selection and convert it to an integer
user_choose_num = int(input("please choose one:"))

# Check which random method the user selected
if user_choose_num == 1 :

     # Generate a random integer between 0 and 1
     com_choose = random.randint(0,1)

     # Convert the random number into a coin side
     if com_choose == 1 :
         com_choose = "head"
     else :
         com_choose = "talis"

     # Get the user's choice
     user_choose = input("please enter Head or Talis\n").lower()

     # Compare the user's choice with the computer's choice
     if user_choose == com_choose :
         print(f"you win\nthe computer choose {com_choose}")
     else :
         print(f"you loss\nthe computer choose {com_choose}")

# Use the second random method if selected
elif user_choose_num == 2 :

    # Generate a random floating-point number between 0 and 1
    com_choose = random.random()

    # Determine the coin side based on the generated number
    if com_choose >= 0.5 :
        com_choose = "head"
    else:
        com_choose = "talis"

    # Get the user's choice
    user_choose = input("please enter Head or Talis\n").lower()

    # Compare the user's choice with the computer's choice
    if user_choose == com_choose:
        print(f"you win\nthe computer choose {com_choose}")
    else:
        print(f"you loss\nthe computer choose {com_choose}")

# Display a message if the user enters an invalid method number
else :
    print("please enter 1 or 2")
