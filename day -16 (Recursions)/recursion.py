#factorial
'''
def factorial(n):
    if n==1:
        return 1
    return n*factorial(n-1)
print(factorial(5))'''




# count of numbers
'''
def count(n):
    if n==0:
        return 0
    return 1+ count(n//10)
    


print(count(567845678))'''

# N**m
'''
def power(n,base):
    res=1
    for i in range(n,base):
        res*=n
    return res
print(power(12,237))'''
