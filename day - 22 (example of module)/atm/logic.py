d={
    123456789:{'pin:':1234,'balance':10000, 'name':'lokesh','trasaction history':[]},
    987654321:{'pin:':1111,'balance':10000, 'name':'sindhu','trasaction history':[]},
    543216789:{'pin:':2222,'balance':100000, 'name':'dhanush','trasaction history':[]},
    9876512345:{'pin:':4444,'balance':100, 'name':'swathi','trasaction history':[]}
    }


def login():
    accnt_num=int(input('enter your accnt number: '))
    pin=int(input('enter your pin number: '))
    if accnt_num in d and d[accnt_num]['pin']==pin:
        print('login sucessfully')
        return True
    else:
        print('dhonga nakodka Dhobeyyi!!') 
        return False
