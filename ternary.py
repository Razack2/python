#ternary  ticket_price = 20 if age >=20 else 5
age = input("Enter your age: ") 
ticket_price = 20 if int(age) >=18 else 5
print(f"The ticket price is ${ticket_price}")
