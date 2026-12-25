class student :
  def __init__(self,name,id):
    self.name = name
    self.id = id
  def info(self):
    print(f"the name of student is {self.name} and id is {self.id}")
  @property 
  def first_name(self):
    l = self.name.split(" ") #  using the split to seprate name..
    return l[0]
  
  @first_name.setter
  def first_name(self,first):
    l = self.name.split(" ") 
    new_name = f"{first} {l[1]}" 
    self.name = new_name

    

s = student("Bhanu singh", 35)
#s.info()
#print(s.first_name())
#s.set_first_name("Rahul")

#print(s.name)
#s.info()


print(s.first_name)
s.first_name = "Jatin"
print(s.name)
