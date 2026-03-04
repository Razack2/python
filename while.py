counter = 0
maximum = 4

while counter < maximum:
    print (counter)
    counter += 1
    
command = ''
while command.lower() != "quit":
    command = input('>')
    print (f"Echo: {command}")
