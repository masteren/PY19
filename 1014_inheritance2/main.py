# サブクラスから、
# スーパークラスのメソッドを
# 呼び出せる。
# [書式]
# super().メソッド名()
class A:
    def a(self):
        print('a')

b = A()

class B(A):
    def b(self):
        self.a()
        super().a()

b = B()
b.a()
b.b()
print('superの実用例1')

class C(A):
    def a(self):
        super().a()
        print('b')

b = C()
b.a()

print('superの実用例2')
class D:
    def __init__(self, id):
        self.id = id
class E(D):
    def __init__(self, id, name):
        super().__init__(id)
        self.name = name

e = E(123, 'abc')
print(e.name)
print(e.id)
