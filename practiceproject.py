# O(n)
def myfunction1(n):
    if(n>0):
        return
    for i in range (0,n+1):
        print("Codingal")
    myfunction1(n/2)
    myfunction1(n/3)

print("O(n)")

# O(1)
def myfunction2(n):
    if(n<=1):
        return
    print("Codingal")
    myfunction2(n-1)

print("O(1)")
