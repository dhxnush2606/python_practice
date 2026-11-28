# using a random module to simulate rolling a dice 5 times and print each result.

# import random
# number = 1
# for i in range(5):
#     print(number,". the outcome is :",random.randint(1,6))
#     number = number+1

    #  ------------------------------------------------------------

# import datetime

# print(datetime.date.today())

# ------------------------------------------------------------------

# import greeting as gr

# print(gr.greet("dhanush"))

# ----------------------------------------------------------------

# from utils import strings,numbers

# n = str(input("enter a text in lower text and it will be converted into a upper case :"))

# print(strings.shout(n))

# a = int(input("enter a number to check whether it is a even or not "))

# print(numbers.is_even(a))

# ---------------------------------------------------------------------------

import random
import string

characters = string.ascii_letters + string.digits

length_input = input("enter a password length(default length is 8)")
length = int(length_input) if length_input else 8 

password = ""
for _ in range(length):
    password += random.choice(characters)

print("the password is :",password)