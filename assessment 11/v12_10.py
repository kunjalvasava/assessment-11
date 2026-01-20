class A:
    def show(self):
        print("Class A")

class B(A):
    def show(seelf):
        super().show()
        print("Class B")

B().show()