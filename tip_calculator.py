meal = input("how much was the meal? ")
percent = input("What percentage would you like to tip? ") 

meal = float(meal[1:])
percent = float(percent[:-1]) /100

tip = meal * percent
print(f"Leave ${tip:.2f}")
