class student:
  school = "SSVMIC" # class atttribute 

  def __init__(self,name,standard,marks, year,school):
    self.name = name
    self.standard = standard 
    self.marks = marks 
    self.year = year
    self.school = school 
 
  def get_info(self):
      print(f"the student name is {self.name} and student is in {self.standard} and the score is {self.marks} in {self.year}") 

s1= student("bhanu",12,455,2025,"DDSSVMIC")
s1.get_info()
print(student.school)# IT PRINT THE CLASS ATTRIBUE BECAUSE here we using the class name
print(s1.school)#IT WILL ALEAYS PRINT THE INSTANCE ATTRIBUTE

# OBJECT intreospection "dir"
print(dir(s1))
s1.get_info()

