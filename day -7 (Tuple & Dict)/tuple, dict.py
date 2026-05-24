'''Python 3.14.4 (tags/v3.14.4:23116f9, Apr  7 2026, 14:10:54) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
l=[1,2,4,5,6,7,7]
sum(l)
32
# false value
any([1,'e','',[],{},(),false])
Traceback (most recent call last):
  File "<pyshell#3>", line 1, in <module>
    any([1,'e','',[],{},(),false])
NameError: name 'false' is not defined. Did you mean: 'False'?
any([1,'e','',[],set{},(),False])
SyntaxError: invalid syntax. Perhaps you forgot a comma?
any([1,'e','',[],set(),False])
True
all([1,'e','',[],set(),False])
False
# tuple


t=tuple(1,2,3,4,5,6,7)
Traceback (most recent call last):
  File "<pyshell#10>", line 1, in <module>
    t=tuple(1,2,3,4,5,6,7)
TypeError: tuple expected at most 1 argument, got 7
a=(1,2,3,4)
x,y,z=a
Traceback (most recent call last):
  File "<pyshell#12>", line 1, in <module>
    x,y,z=a
ValueError: too many values to unpack (expected 3, got 4)
a=(1,2,3)
x,y,z=a
x
1
y
2
z
3
l=[(2+3),4}
SyntaxError: closing parenthesis '}' does not match opening parenthesis '['
l=[(2+3),4]
l
[5, 4]
t=((2+3),4)
t
(5, 4)
l+t
Traceback (most recent call last):
  File "<pyshell#23>", line 1, in <module>
    l+t
TypeError: can only concatenate list (not "tuple") to list
l+l
[5, 4, 5, 4]
t+t
(5, 4, 5, 4)
t
(5, 4)
#concatination
t+('rajesh, mohit')
Traceback (most recent call last):
  File "<pyshell#28>", line 1, in <module>
    t+('rajesh, mohit')
TypeError: can only concatenate tuple (not "str") to tuple
t+('rajesh', 'mohit')
(5, 4, 'rajesh', 'mohit')
t*2
(5, 4, 5, 4)
t=(1,2,3,4,5,6,7,8,9,10,11,12,13)
2 in t
True
t(::2)
SyntaxError: invalid syntax
t[::1]
(1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13)
t[::2]
(1, 3, 5, 7, 9, 11, 13)
t[1::2]
(2, 4, 6, 8, 10, 12)
t[0::2]
(1, 3, 5, 7, 9, 11, 13)
t[-1:-4:-1]
(13, 12, 11)
t[-1:-6:-1]
(13, 12, 11, 10, 9)
t[-1:-3:-2]
(13,)
t[-1:-4:-2]
(13, 11)
# Dictonary

student_data= {'id':b4, 'name':'aparna',"skills":['python','java','sql'],'cgpa':9.8}
Traceback (most recent call last):
  File "<pyshell#44>", line 1, in <module>
    student_data= {'id':b4, 'name':'aparna',"skills":['python','java','sql'],'cgpa':9.8}
NameError: name 'b4' is not defined
student_data= {'id':b4, 'name':'aparna',"skills":['python','java','sql'],'cgpa':9.8}
Traceback (most recent call last):
  File "<pyshell#45>", line 1, in <module>
    student_data= {'id':b4, 'name':'aparna',"skills":['python','java','sql'],'cgpa':9.8}
NameError: name 'b4' is not defined
student_data= ['id':b4, 'name':'aparna',"skills":['python','java','sql'],'cgpa':9.8]
SyntaxError: invalid syntax
student_data= {'id':'b4', 'name':'aparna',"skills":['python','java','sql'],'cgpa':9.8}
datatype(student_data)
Traceback (most recent call last):
  File "<pyshell#48>", line 1, in <module>
    datatype(student_data)
NameError: name 'datatype' is not defined
type(student_data)
<class 'dict'>
student_data= ['id':'b4', 'name':'aparna',"skills":['python','java','sql'],'cgpa':9.8]
SyntaxError: invalid syntax
d={}
d[1]='int'
d
{1: 'int'}
student_data
{'id': 'b4', 'name': 'aparna', 'skills': ['python', 'java', 'sql'], 'cgpa': 9.8}
student_data=aparna_data
Traceback (most recent call last):
  File "<pyshell#55>", line 1, in <module>
    student_data=aparna_data
NameError: name 'aparna_data' is not defined
aparna_data{}
SyntaxError: invalid syntax
aparna_data={}
student_data=aparna_data
aparna_data
{}
student_data
{}
student_data= {'id':'b4', 'name':'aparna',"skills":['python','java','sql'],'cgpa':9.8}
data['id']
Traceback (most recent call last):
  File "<pyshell#62>", line 1, in <module>
    data['id']
NameError: name 'data' is not defined
student_data['id']
'b4'
student_data['age']
Traceback (most recent call last):
  File "<pyshell#64>", line 1, in <module>
    student_data['age']
KeyError: 'age'
>>> student_data.get['age']
Traceback (most recent call last):
  File "<pyshell#65>", line 1, in <module>
    student_data.get['age']
TypeError: 'builtin_function_or_method' object is not subscriptable
>>> 
>>> 
>>> #to add anything to skills or listuse
>>> student_data['skills'].append('flask','reatjs')
Traceback (most recent call last):
  File "<pyshell#69>", line 1, in <module>
    student_data['skills'].append('flask','reatjs')
TypeError: list.append() takes exactly one argument (2 given)
>>> student_data['skills'].append('flask')
>>> student_data['id']
'b4'
>>> # to add more keys values use update
>>> student_data.update(['phone.no':8297869997,'passedout':2026])
SyntaxError: invalid syntax
>>> student_data.update({'phone.no':8297869997,'passedout':2026})
>>> student_data
{'id': 'b4', 'name': 'aparna', 'skills': ['python', 'java', 'sql', 'flask'], 'cgpa': 9.8, 'phone.no': 8297869997, 'passedout': 2026}
>>> 
>>> # to delete particular item
>>> data.pop('phone.no')
Traceback (most recent call last):
  File "<pyshell#78>", line 1, in <module>
    data.pop('phone.no')
NameError: name 'data' is not defined
>>> student_data.pop('phone.no')
8297869997
>>> 
>>> # to remove the last item
>>> student_data.popitem()
('passedout', 2026)
>>> 
>>> # to delete an item
>>> del student_data['skills']
>>> student_data
{'id': 'b4', 'name': 'aparna', 'cgpa': 9.8}
>>> clear student_data'''


#nested dictionary
'''
products={
  'salt': {'stocks':20, 'discount':10, 'price':60},
  'sugar':{'stocks':20, 'discount':10, 'price':60},
  'chilli':{'stocks':20, 'discount':10, 'price':60},
  'bread':{'stocks':20, 'discount':10, 'price':60},
  }

for i in products:
  print(i,products[i]['stocks'],products[i]['discount'],products[i]['price'])'''
