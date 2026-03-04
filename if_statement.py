#if statements

age = input("Enter age:")
if int(age) >= 18:
    print("You're elligible to vote")
    print("Let's go to vote")
else:
    print("You're not elligible to vote")
    
_age = input("Enter your age: ")
your_age = int(_age)

if your_age <5:
    ticket_price = 5
elif your_age < 16:
    ticket_price = 10
else:
    ticket_price = 18
print(f"You'll pay ${ticket_price} for the ticket")
