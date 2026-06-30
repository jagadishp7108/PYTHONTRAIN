'''
class Dog:
    def sound():
        print('BOW BOW')
    def eat(self):
        print('Dog id eating')

class Cat(Dog):
    def sound():
        print('Meow Meow')
#Instance
d=Cat()
d.eat()
'''
class Father:
    def eat(self):
        print('Eating')
class Son(Father):
    def eat():
        print('Son is eating')
#Instance
f=Son()
f.eat()
