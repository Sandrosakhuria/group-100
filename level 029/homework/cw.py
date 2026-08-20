#1) ჩამოწერეთ და თქვენი სიტყვებით ახსენით ყველა დღეს ნასწავლი სტრინგის ფუნქცია

# .upper() wers yvelafes caps lock shi (upper case it)
# .lower() wers yvelafers lowercashi
# capitalize(xxxx winadadebiswin adidebs asoebs
# title() aodebs yvela asos 
#strip() tovebs uazro spacebs
#replace() cVlis sityvas rititac mivutitebt
#find() ezebs asoebs sityvebs da gamoagqvs ramdeni gvaq (rasac mivutitebt)
#count() titqmis igive veunebit asos da ezebs ramdeni gvaq da gamoaqvs




#2) მოიძიეთ ინფორმაცია ამ სტრინგის ფუნქციებზე:
#.split() splitavs sityvebs rasac mivutitebt
text = 'goa best'
result = text.split()
print(result)

#.join()
words =['hello', 'world']
n = ' '.join(words) 
print(n)

#.startswith() 
word = 'python'
print(word.startswith('py'))

#.endswith()
example = 'goa'
print(word.startswith('g'))


#როცა მოიძიებთ, ახსენით თქვენი სიტყვებით თუ რას აკეთებს თითოეული და თითო მაგალითიც მოიყვანეთ.

#3) მომხმარებელს შემოატანინეთ თავისი სახელი და გვარი(ერთ ინფუთში) და დააბრუნეთ ისე რომ სახელიც და გვარიც დიდი 
# ასოთი იწყებოდეს, მაგ.
#input: "saxeli gvari"
#output: "Saxeli Gvari"

user_fullname = input('enter ur name and lastname: ')
print(user_fullname.title())




#4) მომხმარებელს შემოატანინეთ სახელი. თუ ეს სახელი უკვე დიდი ასოთი იწყება, მაშინ მთლიანი სახელი გადააქციეთ 
# დიდ ასოებად და დაპრინტეთ, ხოლო თუ პირველი ასო არ არის დიდი, მაშინ გახადეთ იგი დიდი ასო და დააბრუნეთ,
#  აქ if/else-იც დაგჭირდებათ.

name = input("enter ur name: ")

if name[0].upper():
    print(name.upper())
else:
    print(name.title())



#5) აუცილებლად გადახედეთ რესურსებს და ჩანაწერს.

