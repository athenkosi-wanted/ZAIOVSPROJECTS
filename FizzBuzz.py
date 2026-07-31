print("Welcome to FizzBuzz")
number = int(input("Enter a maximum number:"))
for number in range (1, number + 1):

    if number % 3 == 0 and number % 5 == 0:
        print(f"{number} FizzBuzz")

    elif number % 3 == 0:
        print(f"{number} Fizz")    

    elif number % 5 == 0:
        print(f"{number} Buzz")

    else:
        print(number)    


print("Thank you, Done!")
        

            

