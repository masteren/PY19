# [継承書式]
# class クラス名(継承元クラス名):
class C:
    def c(self):
        print('c')


# Cの性質(メンバー)を継承したDの定義
class D(C):
    pass


d = D()
d.c()

# Cクラスの性質をDクラスに
# 引き継いで（継承して）いるので、
# Dクラスの持ち物に c メソッドがある。


# アトリビュートも引き継がれる。
class A:
    def __init__(self):
        self.id = 0


class B(A):
    pass


b = B()
print(b.id)   # 0

# [用語]
# 継承元を特に、
# ・スーパークラス
# ・上位クラス
# ・親クラス
# 継承先を特に
# ・サブクラス
# ・下位クラス
# ・子クラス
# と言う。

# 基本、親は１つで子は複数の関係

# class クラス名(継承元クラス名):
class E(C):
    def e(self):
        print('e')# class クラス名(継承元クラス名):
class F(C):
    def f(self):
        print('f')
        # class クラス名(継承元クラス名):
class G(C):
    def g(self):
        print('g')

e = E()
e.c()
e.e()

# オーバーライド
#  上書き。スーパークラスのメソッドを
#  サブクラスで上書きすることができる。
#  ※正しくは「奪い」、
class H:
    def h(self):
        print('h')

class G(H):
    # 同一メソッドを再度定義すれば、オーバーライドとなる
    def a(self):
        print('g')
g = G()
g.h()
