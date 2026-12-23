# INHERITANCE IN PAYTHON IS DEFINE AS
# talking the traits from the parent class :

class Animal:
  house = "sikandrabad"
  def __init__(self,name):
    self.name=name
  def speak(self):
      print("SPRAKING ...")
class dog(Animal):
  def speak(self):
    super().speak()# here because of the suoer we are using the traits of parent classs
    print("woof , woof !!")

a = Animal("bruno")
print(a.name)


d=dog("jatin")
d.speak()
print(d.house)

