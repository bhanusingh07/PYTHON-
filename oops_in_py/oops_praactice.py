class dog:
   house = "mine"
   def __init__(self,name,bread):
      self.name = name 
      self.bread = bread
   def bark(self):
      print(f"{self.name} says woof !!")
   def bread_dog(self,):
      print(f"the bread of dog is {self.bread}")

my_dog =dog("bruno","german-sshaperd")
print(my_dog.bread)
my_dog.bark()
my_dog.bread_dog()


other_dog = dog("kutta","paltu")
other_dog.bread_dog()
print(other_dog.name)
