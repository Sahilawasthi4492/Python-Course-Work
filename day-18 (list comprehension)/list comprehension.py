# add every element in list with one
'''
l=[1,2,3,4,5,6]
res=[i+10 for i in l]
print(res)'''

#multiplyng with index with elemnts
'''l=[1,2,3,4,5,6]
for i in range(len(l)):
    print(l[i]*i)'''
"""
l=[1,2,3,4,5,6]
res=[l[i]*i for i in range(len(l))]   # shortcut
print(res)"""


# cubes of list elemnts
'''
l=[1,2,3,4,5,6]
res=[i**3 for i in l]
print(res)'''


# print even number
'''
l=[1,2,3,4,5,6]
for i in l:
    if i%2==0:
        print(i)'''

'''
l=[1,2,3,4,5,6]
res=[i for i in l if i%2==0]    #shortcut
print(res)'''

# append 0for odd actual element for even
'''
l=[1,2,3,4,5,6]
res=[]
for i in l:
    if i%2==0:
        res.append(i)
    else:
        res.append(0)
print(res)'''
'''
l=[1,2,3,4,5,6]
res=[i if i%2==0 else 0 for i in l] #shortcut 
print(res)'''

