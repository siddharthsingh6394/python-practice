n = int(input())

def fact(n):
    if(n == 0 or  n == 1):
        return 1
    return n * fact(n - 1)
ans = fact(6)

print(ans)
#
def display(a):
    c=0
    for i in a:
        if(i%2!=0):
            c=c+1
    print(c)
    nums=[1,2,3,4,5,67]
    display(nums)
#constructor
class MyClass:
    def__init__(self):
        print("This is class init method")
obj=MyClass()
#default