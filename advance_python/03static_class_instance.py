class student :
  school = "SSVMIC"
  def __init__(self,name,id):
    self.name = name 
    self.id = id 
# INSTANCE METHOD (default)
  def info(self):
    print(f"The name of the student is {self.name} and the ID  is { self.id}")
# STATIC METHOD 
  @staticmethod
  def sum(a,b):# it doses not need the self as an argument 
    return a+b
  @classmethod
  def print_school(cls):
    print(cls.school)
  @classmethod
  def change_school(cls,new_school):
    cls.school = new_school


s1 = student("Bhanu", 232)
s2 = student("Jatin",2323)

s1.info()
s2.info()
#s1.sum(3,4) # it will gave an error beecasue right  now the self is present as default TypeError: student.sum() takes 2 positional arguments but 3 were given
#print(s1.sum(3,4))

s1.print_school() # here the old one
s1.change_school("DDSSVMIC")

print(student.school)# here the new one 

