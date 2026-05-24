# functions
'''
def greet(name):
    print(f'namaskar {name}, chalo shurukarthey bina kisi bakcodhi ke')

n=input('enter your name:')
greet(n)'''



'''
def display(name,email,phoneno):
    print(f'name:{name}')
    print(f'email:{email}')
    print(f'phone number:{phoneno}')

display(name='sahil',email='sahilawasth41@gmail.com',phoneno='7013246629')
display(name='ankith',phoneno='7013246698769',email='wertyui@gmail.com')
display(name='sahil',email='sahilawasth41@gmail.com',phoneno='7013246629')'''


'''def display(name,email,phoneno=None,cgpa=None):
    print(f'name:{name}')
    print(f'email:{email}')
    print(f'phone number:{phoneno}')
    print('CGpa:{cgpa}')

display('sahil','sahilawasth41@gmail.com','7013246629',8.8)
display(name='ankith',phoneno='7013246698769',email='wertyui@gmail.com')
display(name='sahil',email='sahilawasth41@gmail.com',phoneno='7013246629')'''

'''
def display(*name):
    print(name)

display('charan')
display('sahil')
display('ankit','amith','akhil')
display('suhas','shanshank','sumith')'''



'''
def display(**name):
    print(name)





display(n1='charan')
display(n2='sahil')
display(n3='ankit',n4='amith',n5='akhil')
display(n6='suhas',n7='shanshank',n8='sumith')'''




#prime number logic
'''
n=int(input('enter the number:'))
c=0
for i in range(2,n//2+1):
    if n%i==0:
        c+=1
print("prime number" if c==0 else 'not prime number')'''


# checking prime using function

def isprime(n):
    for i in range(2,n//2+1):
        if n%i==0:
            return False
        return True

n=int(input())
print("prime number" if isprime(n) else 'not prime number')








