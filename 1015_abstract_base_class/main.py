# class Animal:
#     def __init__(self, name):
#         self.name = name

#     def eat(self):
#         print("eat")

#     def naku(self):
#         pass

# class Cat(Animal):
#     def naku(self):
#         print("meow")

# cat = Cat('neko')
# cat.eat()
# cat.naku()

# 抽象基底クラスを使う
from abc import ABC, abstractmethod

class Animal(ABC):
    def __init__(self, name):
        self.name = name

    def eat(self):
        print("eat")

    @abstractmethod
    def naku(self):
        pass

# animal = Animal("no name")

class Cat(Animal):
    def naku(self):
        print("meow")

cat = Cat("neko")
cat.eat()
cat.naku()
