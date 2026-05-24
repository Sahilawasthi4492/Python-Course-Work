
'''FOR LOOP'''


'''pin =1053

for i in range(5):
    entered_pin=int(input('enter your pin:'))
    if entered_pin==pin:
        print('phone unlockedsuccesfully')
        break
    else:
        print(' u chorr!')
else:
    print('have u forget the pin?')'''




'''n=int(input())
for i in range(1,n,1):
    print(i)'''


'''n=int(input())
m=n%2==0
for i in range(0,n+1,2):
    print(i)'''

'''
n=int(input())
for i in range(0,n%2==1,1):
    print(i)'''
    
    
'''WHILE LOOP'''


'''S=[1,2,34,5,5,6,7,8,9,9,0,8,6,5,4,5,7,9,0]
while 9 in S:
    S.remove(9)
print(S)'''

# print 1 to 10

'''i=1
while i<=10:
    print(i)
    i+=1'''

#even numbers

'''i=100
while i>=2:
    print(i)
    i-=2'''
    
# print mathecatical table
'''n = int(input('enter the number:'))
i=1
while i<=10:
    print(f'{n}x{i}={n*i}')
    i+=1'''

#sum of last digits
'''
n=int(input('enter your number:'))
sum=0
while n>0:
    sum+=n%10
    n//=10
print('sum of digits:',sum)'''


#factorial        
'''
n=int(input('enter number:'))
fact=1
for i in range(1,n+1):
    fact*=i
print(fact)'''


#factors
'''n=int(input('enter your number:'))
for i in range(1,n+1):
    if n%i==0:
        print(i)'''


# after alphabets

'''s=input('say a word:')
res=''
for i in s:
    res+=chr(ord(i)+1)
print(res)'''

# printing with index vaules
'''s=input('enter a word:')
i=len(s)-1
while i>=0:
    print(s[i],i)
    i-=1'''

# first non repeating charecter
'''s=input()
for i in s:
    if s.count(i)==1:
        print(i)
        break
else:
    print('all are repeating')'''


# first repeating character
'''
s=input('enter word:')
for i in s:
    if s.count(i)>=2:
        print(i)
        break
else:
    print('noting is repeating')'''

# reverse the integer
'''n=int(input('enter numbers:'))
rev=0
while n>0:
    rem = n%10
    rev=rev*10+rem
    n//=10
print(rev)'''

# prime Number
'''
n=int(input())
for i in range(2,n):
   if n%i==0:
       print(n)'''


#sum of digits
'''n=int(input('enter number:'))
sum=0
while(n>0):
   sum+=(n%10)
   n//=10
   print(sum,end=" ")'''


#fibonacci series
'''
n=int(input('how many trems should print'))
fib=0
n1,n2=0,1
while(fib<n):
   print(n1)
   n3=n1+n2
   n1=n2
   n2=n3
   fib+=1   '''


#count of divisible by 3
'''
n=int(input('enter number'))
count=0
for i in range(1,n+1):
   if i%3==0:
      count+=1

print(count)'''
#palindrome
'''
n=int(input('enter numbers:'))
rev=0
while n>0:
    rem = n%10
    rev=rev*10+rem
    n//=10
    if rev==n:
       print('its a palindrome')
else:
   print('not a palindrome')'''
#------

'''
n=input()
i=0
j=len(n)-1
while i<j:
    print(n[i], n[j])
    i+=1
    j-=1'''
    
#print multiple of 5 upto n
'''
n=int(input('enter number:'))
for i in range(1,n+1):
    if i%5==0:
        print(i)'''

#print of reverse num using while
'''
n=int(input('enter first number:'))
rev=0
while(n>0):
    rem=n%10
    rev=rev*10+rem
    n=n//10
print(rev)'''
    
#sum of first n numbers
'''
n=int(input('enter number:'))
sum=0
for i in range(1,n+1):
    sum=sum+i
    
print(sum)'''

#print n to 1 using while loop
'''
n=int(input())
while(n>0):
    print(n)
    n-=1'''

#sum of prime numbers upto n
'''
n=int(input())
while n>0:
    for i in range(0,n+1):
        if i%1==i and i%n==0:
            print(i)
            i+=1'''

# check arms strong
'''
n=int(input())
m=n
sum=0
while n>0:
    rem=n%10
    sum+=(rem**3)
    n//=10
if sum==m:
    print('armstrong')
else:
    print('its not armstrong')'''
    

    

    
        
    
    

    



   
       
    
