# 1) მომხმარებელს შემოატანინეთ ასაკი და რიცხვი, თუ მათი ასაკი არის 20ზე მეტი და არჩეული რიცხვი არის ლუწი გამოიტანეთ
# "Congrats!" წინააღმდეგ შემთხვევაში გამოიტანეთ "Try again!"

age = int(input('enter ur age: '))
num = int(input('enter ur num: '))

if age > 20 and  num % 2 == 0:
    print("Congrats!")

else:
    print('try again')

