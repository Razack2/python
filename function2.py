#fuction that  calculates the net price from the selling price, tax and discount

def get_net_price(price, tax=0.07, discount=0.05):
    return price * (1 + tax - discount)

net_price = get_net_price(100)
print(net_price)

net_price = get_net_price(100,0.06)
print(net_price)

#use of keyword arguments
net_price = get_net_price(price=100, discount=0.06)
print(net_price)

#if you do this
#net_price = get_net_price(price=100,0.06) ## you get a syntanx:error: positional argument follows keyword argument
