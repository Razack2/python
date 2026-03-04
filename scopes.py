messaging = "This is global scope"

def outer():
    message = "outer function"
    print(message)
    
    def inner():
        nonlocal message
        message = "inner scope"
        print(message)
        
    inner()
        
outer()

def outer_func():
    print(messaging)
    def inner_func():
        print(messaging)
    inner_func()
outer_func()

