Python 3.14.4 (tags/v3.14.4:23116f9, Apr  7 2026, 14:10:54) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#list of string
input().split()
sahil amit ankit
['sahil', 'amit', 'ankit']
# list of integers
list(map(int,input().split())
     1 2234
     
SyntaxError: invalid syntax. Perhaps you forgot a comma?
1 2 3 4 4
     
SyntaxError: invalid syntax

# list of float values 
list(map(float,input().split())
     2.3 4.5 3.5
     
SyntaxError: '(' was never closed
list(map(float,input().split()))
     
list(map(float,input().split()))
Traceback (most recent call last):
  File "<pyshell#9>", line 1, in <module>
    list(map(float,input().split()))
ValueError: could not convert string to float: 'list(map(float,input().split()))'
list(map(float,input().split()))
     
2.3 4.5 5.
[2.3, 4.5, 5.0]
# how to take set of integrs
     
set(input().split())
     
wer wer we
{'we', 'wer'}
# above is set of strings and below is set of integers
     
set(int,input().split())
     
23 34 43 43
Traceback (most recent call last):
  File "<pyshell#14>", line 1, in <module>
    set(int,input().split())
TypeError: set expected at most 1 argument, got 2
set(map(int,input().split())
    23 4 43
    
SyntaxError: '(' was never closed
set9map(int,input().split()))
     
SyntaxError: unmatched ')'
set(map(int,input().split()))
     
2 3 44 2 
{2, 3, 44}
a,b,c= list(map(int,input(),slipt()))
     
1 2 3 
Traceback (most recent call last):
  File "<pyshell#19>", line 1, in <module>
    a,b,c= list(map(int,input(),slipt()))
NameError: name 'slipt' is not defined. Did you mean: 'list'?
a,b,c= list(map(int,input().slipt()))
     
11 33  44
Traceback (most recent call last):
  File "<pyshell#20>", line 1, in <module>
    a,b,c= list(map(int,input().slipt()))
AttributeError: 'str' object has no attribute 'slipt'. Did you mean: 'split'?
a,b,c= list(map(int,input().split()))
     
22 33 44
a
     
22
2
     
2
b
     
33
c
     
44

a,b,c=list(map(int,input("enter a b c values: ").split()))
     
enter a b c values: 2 3 4
a
     
2
3
     
3
4
     
4
b
     
3
c
     
4
name, roll.no = input('enter name rollno'.split())
     
['enter', 'name', 'rollno']sahil b5
Traceback (most recent call last):
  File "<pyshell#33>", line 1, in <module>
    name, roll.no = input('enter name rollno'.split())
ValueError: too many values to unpack (expected 2)
a=2
     
b=3
     
a+B
     
Traceback (most recent call last):
  File "<pyshell#36>", line 1, in <module>
    a+B
NameError: name 'B' is not defined. Did you mean: 'b'?
a+b
     
5
a-b
     
-1
a*b
     
6
a/b
     
0.6666666666666666
a//b
     
0
a%b
     
2
a%b # it shows remainder
     
2
a**b
     
8
2**3
     
8
5**6
     
15625
7**6 # it deirectlycalculates the numerics
     
117649
2*5
     
10
a==b  # comparision operators
     
False
a!=b
     
True
a>=b
     
False
a<=b
     
True
a<b
     
True
a>b
     
False
# assingment operators
     
a=a+2
     
a
     
4
# without writing thses we can directly write using assinment operators
     
a+=2
     
a
     
6
a-=3
     
a
     
3
a*=2
     
a
     
6
a//=2
     
a
     
3
a**=2
     
a
     
9
a+=b
     
a
     
12
# logical operators
     
a==b
     
False
a%2==0
     
True
a%3==0 and a**2==144 and a==b
     
False
a%3==0 and a**2==144 or a==b
     
True
not a+b==0
     
True
'''mem operator
it used to check in list,str,tuple,dict and set'''
     
'mem operator\nit used to check in list,str,tuple,dict and set'
a= 'sahil, amith,akhil,ankit'
     
sahil in a
     
Traceback (most recent call last):
  File "<pyshell#80>", line 1, in <module>
    sahil in a
NameError: name 'sahil' is not defined
'sahil'in a
     
True
b={1,3,4,5}
     
4 in b
     
True
# its not same for dictionary it checks for key values
     
c={name:sahil, rollno:b5}
     
Traceback (most recent call last):
  File "<pyshell#85>", line 1, in <module>
    c={name:sahil, rollno:b5}
NameError: name 'name' is not defined
c={1:2,2:3,4:4}
     
2 in c
     
True
3 in c
     
False
# identity operator checks the memory refrece
     
a=[123456]
     
b=[123456]
     
a is b
     
False
a is not b
     
True
a==c
     
False
a=c
     
a is c
...      
True
>>> c=d
...      
Traceback (most recent call last):
  File "<pyshell#97>", line 1, in <module>
    c=d
NameError: name 'd' is not defined. Did you mean: 'id'?
>>> d=[]
...      
>>> c=d
...      
>>> a is d
...      
False
>>> a=[12345]
...      
>>> a=c
...      
>>> a is c
...      
True
>>> c=d
...      
>>> a is d
...      
True
>>> # bitwise operator
...      
>>> ~a
...      
Traceback (most recent call last):
  File "<pyshell#107>", line 1, in <module>
    ~a
TypeError: bad operand type for unary ~: 'list'
>>> a=6
...      
>>> a~
...      
SyntaxError: invalid syntax
>>> ~a
...      
-7
>>> a
...      
6
