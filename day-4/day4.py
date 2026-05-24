Python 3.14.4 (tags/v3.14.4:23116f9, Apr  7 2026, 14:10:54) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
name='sahil awaasthi rajesh akhil amith ankith'
name.split('a')
['s', 'hil ', 'w', '', 'sthi r', 'jesh ', 'khil ', 'mith ', 'nkith']
name.split('',2)
Traceback (most recent call last):
  File "<pyshell#2>", line 1, in <module>
    name.split('',2)
ValueError: empty separator
name.split(' ',2)
['sahil', 'awaasthi', 'rajesh akhil amith ankith']
name.partion()
Traceback (most recent call last):
  File "<pyshell#4>", line 1, in <module>
    name.partion()
AttributeError: 'str' object has no attribute 'partion'. Did you mean: 'partition'?
name.rsplit(' ',2)
['sahil awaasthi rajesh akhil', 'amith', 'ankith']
name.partition(' ')
('sahil', ' ', 'awaasthi rajesh akhil amith ankith')
names='sahil .ankit. amith.suhas'
names.partition('.')
('sahil ', '.', 'ankit. amith.suhas')
names.split('.')
['sahil ', 'ankit', ' amith', 'suhas']
# join
'..'.join(names)
's..a..h..i..l.. .....a..n..k..i..t..... ..a..m..i..t..h.....s..u..h..a..s'
# strip
names
'sahil .ankit. amith.suhas'
names='sahil     ankith    akhitll        '
names.strip()
'sahil     ankith    akhitll'
# encode
sahil='superhero'
sahil.encode()
b'superhero'
😉.encode()
SyntaxError: invalid character '😉' (U+1F609)
sahil
'superhero'
sahil='superhero😉'
sahil.encode()
b'superhero\xf0\x9f\x98\x89'
sahil.decode()
Traceback (most recent call last):
  File "<pyshell#23>", line 1, in <module>
    sahil.decode()
AttributeError: 'str' object has no attribute 'decode'. Did you mean: 'encode'?
b'superhero\xf0\x9f\x98\x89'b'superhero\xf0\x9f\x98\x89'

b'superhero\xf0\x9f\x98\x89superhero\xf0\x9f\x98\x89'
b'superhero\xf0\x9f\x98\x89'
.decode()
SyntaxError: multiple statements found while compiling a single statement
'sahil'.startswith('s')
True
'sahil.ap'.endswith('ap')
True
name.isalpha()
False
nmae.isnum
Traceback (most recent call last):
  File "<pyshell#29>", line 1, in <module>
    nmae.isnum
NameError: name 'nmae' is not defined
name.isnum()
Traceback (most recent call last):
  File "<pyshell#30>", line 1, in <module>
    name.isnum()
AttributeError: 'str' object has no attribute 'isnum'. Did you mean: 'isalnum'?
name.isalnum()
False
name.islower()
True
name.isupper()
False
name.isspace()
False
'   sahil'.isspace()
False
'   '.isspace()
True
'sahil'.istitle()
False
'Sahil'.istitle()
True
name.isidentifier()
False
name
'sahil awaasthi rajesh akhil amith ankith'
'1234'.isdigit()
True
'0.9'.isdecimal()
False
'0.9'.isnumeric()
False
l=[1,2,3,3,4,5,5,6,6,66,,7,8]
SyntaxError: invalid syntax
l=[1,2,3,3,4,5,5,6,6,66,7,8]
l
[1, 2, 3, 3, 4, 5, 5, 6, 6, 66, 7, 8]
l=[1,'sahil',[1,2],{1:3},true,none]
Traceback (most recent call last):
  File "<pyshell#49>", line 1, in <module>
    l=[1,'sahil',[1,2],{1:3},true,none]
NameError: name 'true' is not defined. Did you mean: 'True'?
l=[1,'sahil',[1,2],{1:3},True,none]
Traceback (most recent call last):
  File "<pyshell#50>", line 1, in <module>
    l=[1,'sahil',[1,2],{1:3},True,none]
NameError: name 'none' is not defined. Did you mean: 'None'?
l=[1,'sahil',[1,2],{1:3},True,None]
l
[1, 'sahil', [1, 2], {1: 3}, True, None]
p=[8,9,0,7,6,]
l+p
[1, 'sahil', [1, 2], {1: 3}, True, None, 8, 9, 0, 7, 6]
l=[1,'sahil',[1,2],{1:3},True,None]
l
[1, 'sahil', [1, 2], {1: 3}, True, None]
l=+p
Traceback (most recent call last):
  File "<pyshell#57>", line 1, in <module>
    l=+p
TypeError: bad operand type for unary +: 'list'
l=l+p
l[1]
'sahil'
l[4]
True
l[-1]
6
l[:2]
[1, 'sahil']
l
[1, 'sahil', [1, 2], {1: 3}, True, None, 8, 9, 0, 7, 6]
l[:6]
[1, 'sahil', [1, 2], {1: 3}, True, None]
l[:2]
[1, 'sahil']
l[2:]
[[1, 2], {1: 3}, True, None, 8, 9, 0, 7, 6]
l[::2]
[1, [1, 2], True, 8, 0, 6]
l[1::2]
['sahil', {1: 3}, None, 9, 7]
l[1]='amith'
l
[1, 'amith', [1, 2], {1: 3}, True, None, 8, 9, 0, 7, 6]
# modifythe least


l.append('dinesh')
l
[1, 'amith', [1, 2], {1: 3}, True, None, 8, 9, 0, 7, 6, 'dinesh']
l.extend(12,45,78)
Traceback (most recent call last):
  File "<pyshell#76>", line 1, in <module>
    l.extend(12,45,78)
TypeError: list.extend() takes exactly one argument (3 given)
l.extend([12,45,78])
l
[1, 'amith', [1, 2], {1: 3}, True, None, 8, 9, 0, 7, 6, 'dinesh', 12, 45, 78]
l.sorted()
Traceback (most recent call last):
  File "<pyshell#79>", line 1, in <module>
    l.sorted()
AttributeError: 'list' object has no attribute 'sorted'. Did you mean: 'sort'?
sorted(1)
Traceback (most recent call last):
  File "<pyshell#80>", line 1, in <module>
    sorted(1)
TypeError: 'int' object is not iterable
sorted(l)
Traceback (most recent call last):
  File "<pyshell#81>", line 1, in <module>
    sorted(l)
TypeError: '<' not supported between instances of 'str' and 'int'
sorted(p)
[0, 6, 7, 8, 9]
max(p)
9
>>> min(p)
0
>>> len(p)
5
>>> len(l)
15
>>> l.index("dinesh")
11
>>> l.srot()
Traceback (most recent call last):
  File "<pyshell#88>", line 1, in <module>
    l.srot()
AttributeError: 'list' object has no attribute 'srot'
>>> l.sort()
Traceback (most recent call last):
  File "<pyshell#89>", line 1, in <module>
    l.sort()
TypeError: '<' not supported between instances of 'str' and 'int'
>>> l.reverse()
>>> l
[78, 45, 12, 'dinesh', 6, 7, 0, 9, 8, None, True, {1: 3}, [1, 2], 'amith', 1]
>>> reverse(l)
Traceback (most recent call last):
  File "<pyshell#92>", line 1, in <module>
    reverse(l)
NameError: name 'reverse' is not defined. Did you mean: 'reversed'?
>>> reversed(l)
<list_reverseiterator object at 0x000002498D06C6D0>
>>> l
[78, 45, 12, 'dinesh', 6, 7, 0, 9, 8, None, True, {1: 3}, [1, 2], 'amith', 1]
>>> l.sort()
Traceback (most recent call last):
  File "<pyshell#95>", line 1, in <module>
    l.sort()
TypeError: '<' not supported between instances of 'str' and 'int'
>>> l.reverse()
>>> l
[1, 'amith', [1, 2], {1: 3}, True, None, 8, 9, 0, 7, 6, 'dinesh', 12, 45, 78]
>>> n=l.copy()
>>> n.append(10)
>>> n
[1, 'amith', [1, 2], {1: 3}, True, None, 8, 9, 0, 7, 6, 'dinesh', 12, 45, 78, 10]
\
>>> l
[1, 'amith', [1, 2], {1: 3}, True, None, 8, 9, 0, 7, 6, 'dinesh', 12, 45, 78]
