#1.
#შექმენი greet(name) ფუნქცია, რომელსაც გადაეცემა სახელი და დაპრინტავს:
#გამარჯობა, (სახელი)!

def greet(name):
    print('hello ', name)
greet('sandro')  

#2.
#შექმენი double(number), რომელიც მიღებულ რიცხვს გააორმაგებს და გამოიტანს ტერმინალში.

def double(number):
    print(number * 2)
double(20)

#3.
#შექმენი square(number), რომელიც დაპრინტავს რიცხვის კვადრატს.

def square(number):
    print(number * 8)
square(8)


#4. ორი რიცხვის ჯამი
#შექმენი sum(a, b), რომელიც დააბრუნებს ორი რიცხვის ჯამს, აქ გამოიყენეთ return.

def sum(a, b):
    return a + b
output = sum(6,8)
print(output )


