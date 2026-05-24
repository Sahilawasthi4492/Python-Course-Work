Python 3.14.4 (tags/v3.14.4:23116f9, Apr  7 2026, 14:10:54) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
d={}
len(d)
0
d{1:1, 2:4,3:4,5:6,7:87}
SyntaxError: invalid syntax
d={1:1, 2:4,3:4,5:6,7:87}
d.get(0)
d.get(3)
4
d.setdefault(7,0)
87
d.setdefault(9,87)
87
d
{1: 1, 2: 4, 3: 4, 5: 6, 7: 87, 9: 87}
type(d)
<class 'dict'>
s={2,3,4,5,5}
type(s)
<class 'set'>
s={}
len(s)
0
d.setdefault('name','sahil')
'sahil'
d=
SyntaxError: invalid syntax
d
{1: 1, 2: 4, 3: 4, 5: 6, 7: 87, 9: 87, 'name': 'sahil'}
type(s)
<class 'dict'>
s=set()
type(s)
<class 'set'>
len(s)
0



#set

s=set()
s={1,2,3,4,6,9,4,35,78,8,75}
s
{1, 2, 3, 4, 35, 6, 8, 9, 75, 78}
s.add(1)
s.add('sahil')
s.add(2.2)
s.add([})
SyntaxError: closing parenthesis '}' does not match opening parenthesis '['
s.add([])
Traceback (most recent call last):
  File "<pyshell#33>", line 1, in <module>
    s.add([])
TypeError: cannot use 'list' as a set element (unhashable type: 'list')
s.add(())
s
{1, 2, 3, 4, 35, 6, 'sahil', 8, 9, 2.2, 75, 78, ()}
s.add(Flase)
Traceback (most recent call last):
  File "<pyshell#36>", line 1, in <module>
    s.add(Flase)
NameError: name 'Flase' is not defined. Did you mean: 'False'?
s.add(False)
c= set()
s+c
Traceback (most recent call last):
  File "<pyshell#39>", line 1, in <module>
    s+c
TypeError: unsupported operand type(s) for +: 'set' and 'set'
s|c
{False, 1, 2, 3, 4, 35, 6, 'sahil', 8, 9, 2.2, 75, 78, ()}
s&c
set()
S - c
Traceback (most recent call last):
  File "<pyshell#42>", line 1, in <module>
    S - c
NameError: name 'S' is not defined. Did you mean: 's'?
s -c
{False, 1, 2, 3, 4, 35, 6, 'sahil', 8, 9, 2.2, 75, 78, ()}
c-s
set()
c>s
False
c<s
True
sort(s)
Traceback (most recent call last):
  File "<pyshell#47>", line 1, in <module>
    sort(s)
NameError: name 'sort' is not defined. Did you mean: 'sorted'?
sorted(s)
Traceback (most recent call last):
  File "<pyshell#48>", line 1, in <module>
    sorted(s)
TypeError: '<' not supported between instances of 'str' and 'int'
s.pop()
False
s
{1, 2, 3, 4, 35, 6, 'sahil', 8, 9, 2.2, 75, 78, ()}
c.pop()
Traceback (most recent call last):
  File "<pyshell#51>", line 1, in <module>
    c.pop()
KeyError: 'pop from an empty set'
s.remove('sahil")
         
SyntaxError: unterminated string literal (detected at line 1)
s.remove('sahil')
         
s.remove('sahil')
         
Traceback (most recent call last):
  File "<pyshell#54>", line 1, in <module>
    s.remove('sahil')
KeyError: 'sahil'
s.discard('sahil')
         
s.discard(2,3)
         
Traceback (most recent call last):
  File "<pyshell#56>", line 1, in <module>
    s.discard(2,3)
TypeError: set.discard() takes exactly one argument (2 given)
s.del(2,3)
         
SyntaxError: invalid syntax
s.popitems(2,3)
         
Traceback (most recent call last):
  File "<pyshell#58>", line 1, in <module>
    s.popitems(2,3)
AttributeError: 'set' object has no attribute 'popitems'
s.clear(3,4)
         
Traceback (most recent call last):
  File "<pyshell#59>", line 1, in <module>
    s.clear(3,4)
TypeError: set.clear() takes no arguments (2 given)
s.intersection_update(c)
         
s
         
set()
c
         
set()
s=c
         
s=(2,3,33,4,5,6,67,7)
         
c
         
set()
s.add(23)
         
Traceback (most recent call last):
  File "<pyshell#66>", line 1, in <module>
    s.add(23)
AttributeError: 'tuple' object has no attribute 'add'
type(s)
         
<class 'tuple'>
s=set()
...          
>>> type(s)
...          
<class 'set'>
>>> s.add(23)
...          
>>> c
...          
set()
>>> s
...          
{23}
>>> s=c
...          
>>> s.add(24)
...          
>>> c
...          
{24}
>>> #if else condition statement
...          
>>> # positive or negative
...          
>>> num=int(input())
...          
num=int(input())
Traceback (most recent call last):
  File "<pyshell#78>", line 1, in <module>
    num=int(input())
ValueError: invalid literal for int() with base 10: 'num=int(input())'
>>> num=int(input())
...          
if
Traceback (most recent call last):
  File "<pyshell#79>", line 1, in <module>
    num=int(input())
ValueError: invalid literal for int() with base 10: 'if'
>>> 
>>> 
>>> 
>>> year=int(iput())
...          
Traceback (most recent call last):
  File "<pyshell#83>", line 1, in <module>
    year=int(iput())
NameError: name 'iput' is not defined. Did you mean: 'input'?
