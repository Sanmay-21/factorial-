#code:1 factorial using loop 
n=int(input("enter the number: "))
product=1
for i in range(1,n+1):
    product = product * i
print(f"factorial of the {n} is {product}")

#code:2 factorial using recursion 
def factorial(n):
    if(n==0 or n==1):
        return 1
    else:
        return n* factorial(n-1)#function calling itself i.e recursion
n=int(input("enter the number: "))
print(f"factorial of the {n} is {factorial(n)}")