# Data Encapsulation :
class BankAccount:
    def(self, owner, balance):
        self.owner = owner          
        self.__balance = balance    

    def get_balance(self):
        return self.__balance

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount

account = BankAccount("Alice", 1000)
account.deposit(500)
print(account.get_balance())

# Inheritance :
class Animal:
    def(self, name):
        self.name = name

    def eat(self):
        return f"{self.name} is eating."

class Dog(Animal): 
    def bark(self):
        return f"{self.name} says Woof!"

my_dog = Dog("Buddy")
print(my_dog.eat())
print(my_dog.bark())

# Polymorphism :
class Cat:
    def make_sound(self):
        return "Meow"

class Dog:
    def make_sound(self):
        return "Woof"

for pet in [Cat(), Dog()]:
    print(pet.make_sound())
    
# Abstraction :
 from abc import ABC, abstractmethod

class Vehicle(ABC): 
    @abstractmethod
    def start_engine(self):
        pass

class Car(Vehicle):
    def start_engine(self):
        return "Car engine started. Injecting fuel..."

my_car = Car()
print(my_car.start_engine()) 

