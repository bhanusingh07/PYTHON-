# here we ddoing the operatior over loding 

class vector:
  def __init__(self,x,y):
    self.x =x 
    self.y = y

  def sum(self,p):
    return vector((self.x + p.x), self.y + p.y)
  
  def print_vector(self):
     print(f"X is {self.x} Y is {self.y}")

  def __add__(self, p):
    return vector((self.x + p.x), self.y + p.y)

 

vector1 = vector(55,55)
vector2 = vector(54,65)
# p = vector1 + vector2  if i dont use the __add__ operator then it gave me an error of " unsupported operand type(s) for +: 'vector' and 'vector'"

# After using the operator __add__
p = vector1 + vector2 # here we overload the sum operator using the operator __add__
p = vector1.sum(vector2) # without overloading the operator or via making an function named sum   
p.print_vector()
