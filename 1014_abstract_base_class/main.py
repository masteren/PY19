# 抽象基底クラス
# より現実に即した堅牢な設計が可能になる。
# まずは継承から。
# 猫クラスと犬クラス。
# どちらも名前を持ち、ご飯を食べる。
# でも鳴き声は違う。
class Cat:

    def __init__(self, name):
        self.name = name
    def eat(self):
        print('eat')
    def naku(self):
        print('meow')

cat = Cat('neko')
cat.eat()
cat.naku()

class Dog:

    def __init__(self, name):
        self.name = name
    def eat(self):
        print('eat')
    def naku(self):
        print('bark')

dog = Dog('neko')
dog.eat()
dog.naku()
