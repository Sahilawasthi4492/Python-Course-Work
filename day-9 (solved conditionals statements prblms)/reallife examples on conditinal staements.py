'''"moblie battery alert"
charging= int(input())
if charging<=20:
    print('Alret:charging is low')'''


" discount calculator"

'''discount=int(input('enter the discount:'))
price=int(input('enter the price:'))
if discount:
    price-= price*(discount/100)
    print('price:',price)
else:
    print( 'no discount')'''



'''
" user login authentication"
data={
    'sahilawasthi41@.com':'sahil123',
    'pranaya21@.com':'pranaya',
    'apppuuu@06':'awa123',
    }
email = input("enter email:")
password=input("enter password:")
if data.get(email)==password:
    print('login sucessfull')
else:
    print ('login credentials are invalid')'''



" opt checker"
'''
import random
otp = random.randint(111111,999999)
print('your otp is:',otp)
userotp=input('enter otp:')
if userotp==otp:
    print('verifeid succesfully')
else:
    print('otp is invaid')'''




" price estimation"

'''hr,min =list(map(int,input("enter the time(HH:MM):").split(":")))
price=30
fare=0
if 0<=hr<=23 and 0<=hr<=59:
    if 8<=hr<=16:
        fare=40
    elif 17<=hr<=23:
        fare=100
    elif 23<=hr<=7:
        fare=140
    print("extra fare:",fare)
    print('total fare:',price+fare)
else:
    print('invalid time')''''




