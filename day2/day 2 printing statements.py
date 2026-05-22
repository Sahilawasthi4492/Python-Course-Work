Python 3.14.4 (tags/v3.14.4:23116f9, Apr  7 2026, 14:10:54) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
a= 10
b=10.2
print (a,b,c)
Traceback (most recent call last):
  File "<pyshell#2>", line 1, in <module>
    print (a,b,c)
NameError: name 'c' is not defined
b=10.2

c='python'
print (a,b,c)
10 10.2 python
print('a=',a, "b=",b, "c=",c)
a= 10 b= 10.2 c= python
print("a=",a, 'b=',b, 'c=',c, sep=" ")
a= 10 b= 10.2 c= python
print("a=",a, 'b=',b, 'c=',c, sep="")
a=10b=10.2c=python
print("a=",a, 'b=',b, 'c=',c, sep='\t')
a=	10	b=	10.2	c=	python
print("a=",a, 'b=',b, 'c=',c, sep="\t",end='\n\n')
a=	10	b=	10.2	c=	python

>>> print(f'a={a},b={b},c{c}')
a=10,b=10.2,cpython
>>> print('a=%d, b=%f, c=%s'5(a,b,c))
SyntaxError: invalid syntax. Perhaps you forgot a comma?
>>> print('a=%d, b=%f, c=%s'%(a,b,c))
a=10, b=10.200000, c=python
>>> 
>>> print ('a={} b={} c={}'.format(a,b,c))
a=10 b=10.2 c=python
>>> print ('a={3} b={2} c={0}'.format(a,b,c))
Traceback (most recent call last):
  File "<pyshell#17>", line 1, in <module>
    print ('a={3} b={2} c={0}'.format(a,b,c))
IndexError: Replacement index 3 out of range for positional args tuple
>>> print ('a={1} b={2} c={0}'.format(a,b,c))
a=10.2 b=python c=10
>>> 
>>> # input values
>>> name=input()
sahil
>>> name
'sahil'
>>> name('enter name:')
Traceback (most recent call last):
  File "<pyshell#23>", line 1, in <module>
    name('enter name:')
TypeError: 'str' object is not callable
>>> KeyboardInterrupt
>>> name= input('enter name: ')
enter name: sahil
>>> # to take integers as a input u neeed to add int(input)
>>> age=int(intput())
    age=int(intput())
NameError: name 'intput' is not defined. Did you mean: 'input'?
>>> age=int(input())
21
age


