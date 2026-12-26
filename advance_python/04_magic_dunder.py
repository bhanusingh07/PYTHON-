# dunder method are like double underscore methods ex : __init__ , __add__ __str__ etc 

class student :
  school = "SSVMIC"
  def __init__(self,name,id):
    self.name = name 
    self.id = id 
  def __str__(self):
    return f"The {self.name} has an id {self.id}"
  
  def __repr__(self):
    return f"The {self.name} has an id {self.id}"    
  
  @staticmethod
  def __add__(a,b):
    return a + b

  def __len__(self):
    return len(student)


s = student("Bhanu",45)
s1 = student("Nanu",555)

print(repr(s1))
print(str(s))
