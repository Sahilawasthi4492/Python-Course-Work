'''add = lambda a,b:a+b
print(add (3,4))'''

#user input
'''
n=int(input())
m=int(input())
add= lambda n,m:n+m

print(add(n,m))'''

# even check
'''
check= lambda num:'even' if num%2==0 else 'odd'
print(check(3))'''

# square
'''
sqr=lambda num:num**2
print(sqr(4))'''

#max of two numbers
'''
check=lambda a,b:max(a,b)
print(check(9,0))'''
'''
check= lambda a,b: a if a>b else b
print(check(2,4))'''

# len of string
'''
check= lambda a:len(a)
print(check('asdfghjk'))'''

# check vowel
'''
check= lambda a:'starts with vowel ' if a[0]in 'aeiouAEIOU' else 'not starts with consonents'
print(check('asdfghjk'))'''



#  extract domain from email
'''
extract= lambda email: email.split('@')[-1]
print(extract('sahilawasthi41@gmail.com'))'''



# leap year
'''
check =lambda year: 'leap year' if year%400==0 or (year%4==0 and year%100!=0) else ' not leap year'
print(check(2026))'''

# last digit of number
'''
give = lambda num:num%10
print(give(24))'''

# squaring each element in list
'''
l=[1,2,3,4,5,6]
res=list(map(lambda i:i**2,l))
print(res)'''


#upper case every element in list
'''
l=['ertyui','ertyui','xcv']
res=list(map(lambda i:i.upper(),l))
print(res)'''

# sorting based on value
'''
s={'sahil':23, 'dinews':54,'ankit':78,'amith':90}
print(dict(sorted(s.items())))
print(dict(sorted(s.items(),key = lambda i:i[1])))
print(dict(sorted(s.items(),key= lambda i:i[1], reverse = True)))'''





# filter for even numbers
'''
s=[1,2,3,4,6,7,8,0,9,7,7,7,6,5,5,5,4,4,4,4,33,3,2,22,2,2]
res=list(filter(lambda i:i%2==0,s))
print(res)'''


# words starting consonents
'''
l=['operators','control', 'contional','oops','files','exception']
res=list(filter(lambda i: i[0] not in "aeiouAEIOU",l))
print(res)'''


# dis using funcion
'''
data={
'dell':{'stock':0,'price':89000},
'lenova':{'stock':0,'price':89000},
'mac':{'stock':0,'price':89000},
'hp':{'stock':0,'price':89000},
'thinkpad':{'stock':0,'price':89000}
}
res=list(filter( lambda i: data[i]['stock']==0,data))
print(res)'''


# reduce - used combine in one line
'''
from functools import reduce

l=[1,1,2,4,5,6,6,7,8,8,90,7,6,5,4,43,33]
ms= reduce(lambda sum,i:sum+i,l)
s=reduce(lambda sum, i:i *sum,l)
print(ms,s)'''

# gnerator keyword( yeild)
'''
def reels():
    r=['1...100', '101....200', '201...300','301...400']
    for i in r:
        yield i
scrolls = reels()
print(next(scrolls))'''


# by own 

#square of number using lambda
'''
s=lambda square:square**2
print(s(23))'''

#check if num is even or not using lambda
'''
s=lambda num:'True' if num%2==0 else 'Flase'
print(s(6))
print(s(5))'''

#max of two numbers
'''
check=lambda a,b:max(a,b)
print(check(4,9))
print(check(7,3))'''

'''check=lambda a,b: a if a>b else b
print(check(4,9))'''

# multiply of two numbers using lambda
'''
check=lambda a,b:a*b
print(check(2,5))
print(check(4,3))'''


#leapyear using lambda
'''
leapyear=lambda year: "its leapyear" if year%400==0 or (year%4==0 and year%100!=0) else 'not a leap year'
print(leapyear(2034))'''

#reverse using lambda 
'''check=lambda num, res=0:res if num==0 else check(num//10,res*10+num%10)
print(check(2345))'''

# extract domain from email using lambda
'''
extract=lambda email:email.split('@')[-1]
print(extract('sahilawasthi@gmail.com'))'''

#sort word in list by their lenght
sort =lambda list:sort.list(len
