class A:
    def methodA(self):
        print("A")

class B:
    def methodB(self):
        print("B")
        
class C(A, B):   
    def methodC(self):
        print("C")

c = C()
c.methodA() 
c.methodB() 
c.methodC()  
