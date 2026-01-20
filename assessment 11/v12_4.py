class A:
    def a(self):
        print("Class A")

class B:
    def b(self):
     print("Class B")

class C(A,B):
      pass 
   
c = C()
c.a()
c.b()   

               