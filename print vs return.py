#print v/s return
'''def cal(a,b):
    print(a+b)
cal(3,4)'''


'''def cal(a,b):
    return(a+b)
print(cal(5,6))'''

'''def add(a,b):
    c=a+b
    d=a-b
    e=a*b
    print(c)
    print(d)
    print(e)
add(5,7)'''

'''def add(a,b):
    c=a+b
    d=a-b
    e=a*b
    #return c
    #return d
    #return e
    return c,d,e
print(add(2,4))'''

#keywords and positional arguments
'''def Details(id,name,mailid):
    id=12
    name="harshi"
    mailid="harshi@gmail.com"
    print(id,name,mailid)
Details (id="id",name="name",mailid="mailid")'''

'''def Details(id,name,mailid):
    print(id,name,mailid)
Details(id="id",name="name",mailid="mailid")
Details(id=12,name="harshi",mailid="harshi@gmail.com")
Details(id=30,name="mrudhu",mailid="mrudhu@gmail.com")
Details(id=15,name="gaya3",mailid="gaya3@gmail.com")
Details(123,"har","h@gmail.com")
Details("har",1234,"h@gmail.com")
Details(mailid="mrudhu@gmail.com",id=30,name="mrudhu")'''


#default arguments
'''def Grocery(item,price):
    print("item is %s" %item)
    print("price is %.2f" %price)
Grocery("rice", 1500)'''

'''def Grocery(item="sugar",price=300):
    print("item is %s" %item)
    print("price is %.2f" %price)
Grocery()'''


'''def Grocery(item,price=200):
    print("item is %s" %item)
    print("price is %.2f" %price)
Grocery("dal")'''

'''def Grocery(item="ghee",price):
    #non def arg follows def arg
    print("item is %s" %item)
    print("price is %.2f" %price)
Grocery(500)'''

#cake,price,qty
def Bakery(cake,price,quantity):
    print("item is %s" %item)
    print("price is %.2f" %price)
    print("quantity is %.2f" %quantity)
Grocery("chocolate cake",1600,1kg)
