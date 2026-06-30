# Default Constructor
class Student:
    batch=4 # DATA
    # name='K' --> Parameterized 
    def __init__ (self,name): # METHOD
        self.name=name
        print(self.name)
        
# Create the instance/object of class
s1=Student('K')