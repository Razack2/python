#in for loops 
for index in range(10):
    print(index)
    if index == 3:
        break
        
#for nested for loops 
for x in range(5):
    for y in range(5):
       if y > 1:
            break
    print(f"({x},{y})")
#break with while loops
print ('-- Help: type quit to exit -- ')
while True:
    color = input("Enter your favorite color:")
    if color.lower() == 'quit':
             break
             
    
