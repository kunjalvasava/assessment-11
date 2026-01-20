class Base:
    def show(self):
        print("Base class")

class Derived(Base):
    def show(self):
        print("Derived class")

Derived().show()
