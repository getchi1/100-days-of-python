def add(*args):
    #print(args)
    sum = 0
    for n in args:
        sum += n

    #print(sum)

add(1,2,3,4,5,6)

def calculate(n, **kwargs):
    print(kwargs)
    n += kwargs["add"]
    n *= kwargs["multiply"]
    print(n)

calculate(1, add=3, multiply=4)
