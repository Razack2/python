def greet():
    """Display a greeting to users"""
    print('Hi')
    
greet()

#using parameters
def greetings(name):
    print(f"Good Afternoon {name}")

#calling a function by passing a variable
first_name = "King Raza"
greetings(first_name)
greetings("John")

#parameters=name vs arguments=John

def greet(name):
    return f"Hi {name}"

greeting = greet("Jonathan")
print(greeting)

#multiple parameters
def sum(a, b):
    return a + b

total = sum(10, 20)
print(total)


#function with default parameters
def greet_d(Fname, message= "Hello"):
    return f"{message} {Fname}"

#greeting_d = greet_d('John', 'Hi')
greeting_d = greet_d('John')
print(greeting_d)

