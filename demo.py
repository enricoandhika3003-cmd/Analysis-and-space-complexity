n = int(input("Enter random value for n: "))

i = 1

while i<n:
    print(i)
    i = i*2


def factorial(n):
    if n == 1:
        return 1
    return n*factorial(n-1)

#Big O (n)
def func(n):
    if n<=1:
        return
    print(n)
    func(n/2)
    func(n/2)

func(8)

#Big O (n)
def func2(n):
    if n==0:
        return
    print(n)
    func2(n-1)

func2(5)