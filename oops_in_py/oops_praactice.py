'''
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


class Car :
  def drive(self):
     print(f"Car is moving")

c = Car()
c.drive()

class person :
   def __init__(self,name , age ):
      self.name = name
      self.age = age
   def print_info(self):
      return print(f"the persons age is {self.age} and the name is {self.name}")

p1 = person("Bhanu ",20)
p2 = person("Jatin",19)

p1.print_info()
p2.print_info()
'''

class Animal:
  def sound(self):
    print("Some sound")

class dog(Animal):
  def sound(self):
    print("Bark !!")

C=Animal()
C.sound()

d = dog()
d.sound()
