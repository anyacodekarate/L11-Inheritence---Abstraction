from abc import ABC,abstractmethod

class Animal(ABC):
    @abstractmethod
    def move(self):
        pass

class Human(Animal):
    def move(self):
        print("I can walk and run")

class Snake(Animal):
    def move(self):
        print("i can crawl")

class Dog(Animal):
    def move(self):
        print("I can bark")

class Cat(Animal):
    def move(self):
        print("I can meowww")

R=Human()
R.move()

K=Snake()
K.move()

L=Dog()
L.move()

M=Cat()
M.move()
