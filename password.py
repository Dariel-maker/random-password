#this checks numbers divisible by 2 but not by 3 from 1-100
for num in range(1, 101): #set the range of numbers
    #checks if the current number is divisble by or by 3
    verified = num % 2
    avoid = num % 3
    #if the current number is divisble by 3. Python skips it
    if avoid == 0:
        continue
    #if it's divisible by 2. Python prints it at the console
    elif verified == 0:
        print(f"these are the numbers: {num}")
