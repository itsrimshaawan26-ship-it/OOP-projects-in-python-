# # OOP, Class , Object,encapsulation,access modifires 
# # inheritence (parent to chlid )
# # parent
# class A:
#     def __init__(self,name):
#         self.name=name
        
#     def greet(self):
#         print(self.name)
        
# # child
# class B(A):
#     def greet(self):
#         print(f"hello {self.name}")

# # object
# obj1=A("Rimsha")
# obj2=B("Rameen")

# obj1.greet()
# obj2.greet()

        
        #Task 
class shape:
    def area(self):
        pass
class circle(shape):
    def __init__(self, radius):
        self.radius=radius
        
    def area(self):
         return 3.14 * self.radius * self.radius
     
class Rectangle(shape):
    def __init__(self,width ,height ):
        self.width=width
        self.height=height
    def area(self):
         return self.width * self.height
     
shapes=[circle(5), Rectangle(4, 6)]
for i in shapes:
    print(i.area())
    
        
       
        