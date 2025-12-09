# Method resolution order

# Pierwsza
#mro


class A:
    def m(self):
        print("A")

class B(A):
    def m(self):
        print("B")

class C(A):
    def m(self):
        print("C")

class D(B, C):
    pass

print(D.mro())


class A:
    def m(self):
        print("A")
        super().m()

class B(A):
    def m(self):
        print("B")
        super().m()

class C(A):
    def m(self):
        print("C")
        super().m()

class D(B, C):
    def m(self):
        print("D")
        super().m()


print(D().m())



