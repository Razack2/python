value = input('Enter a Value: ')
print(value)

price = input('Enter the price($): ')
tax = input ('Enter the tax rate (%): ')

net_price = int(price) * int(tax) / 100
print(f'The net price is ${net_price}')
#other conversions 1.float(str) 2.bool(val) 3.str(val)

#getting the type of the  value
print(type(100))
print(type(2.0))
print(type("hello"))
print(type(True))
