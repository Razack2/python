message = "Hello, World!"
print(message)

message = 'Good Bye!'
print(message)

message = "It's a string"
print(message)

message = '"Beautiful is better than ugly." Said Tim Peters'
print(message)
help_message = '''
Usage:mysql command
     -h hostname
     -d database name
     -u username 
     -p password
'''
print(help_message)

name = 'John'
message = f'Hi {name}'
print(message)

#concatenation
greeting = 'Good ' 'Morning!'
print(greeting)

greeting = 'Good'
time = ' Afternoon'
greeting = greeting + time + '!'
print(greeting)

#accessing string elements
str = "Python String"
print(str[0]) #p
print(str[1]) #y

print(str[-1])
print(str[-2])

#getting the length of the string
str_len = len(str)
print(str_len)

#slicing strings
print(str[0:2])
#print(start:end)

#strings are immutable
#create new one from existing string 
new_str = 'J' + str[1:]
print(new_str)
