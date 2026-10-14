class A:
    def a(self):
        print('a')

class B(A):
    def b(self):
        print('b')

class C(B):
    def c(self):
        print('c')

c = C()
c.a()
c.b()
c.c()

# 多重継承可
class D:
    def d(self):
        print('d')
class E:
    def e(self):
        print('e')
class F(D, E):
    def f(self):
        print('f')
