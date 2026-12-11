import random

def greeting(name):
    name = name.capitalize()
    print(f"Hi {name}, how you doing? I hope good.")
    
user_name = input("What is your name ? \n")
print()
greeting(user_name)
print()

def get_password(num):
    alphabet_numbers = "abcdefghijklmnopqrstuvwxyz0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    verified = 0
    password = ""
    while verified != num:
        password += random.choice(alphabet_numbers)
        verified += 1
    return password
    
chars = int(input("How many characters long do you want your password to be ?: \n"))
print()
print(f"Here is your password: \n {get_password(chars)}")
