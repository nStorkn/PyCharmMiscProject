class Latajacy:
    def doLataj(self):
        print("Fru")

class Plywajacy:
    def doPlywaj(self):
        print("Plum")

class Chodzacy:
    def doChodz(self):
        print("Tup")

class Kaczka(Latajacy, Plywajacy, Chodzacy):
    pass

k = Kaczka()
k.doLataj()
k.doPlywaj()
k.doChodz()

class A:
    def info(self):
        print("A")

class B(A):
    def info(self):
        print("B")


class C(A):
    def info(self):
        print("C")


class D(B, C):
    def info(self):
        print("B")

d = D()
d.info()
print(D.mro())

class X:
    def show(self):
        print("X")

class Y(X):
    def show(self):
        print("Y")
        super().show()

class Z(X):
    def show(self):
        print("Z")
        super().show()

class W(Y, Z):
    def show(self):
        print("W")
        super().show()

w = W()
w.show()
print(W.mro())