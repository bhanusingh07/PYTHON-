# DECORATOR IN PYTHON : Decorator is dfine as  a function wwhich take function as parameter and create a new function using it and returns a new funcrtion and the exesting function  changes completely  
#
""
'''
def decorator(func):
  def new_function():
    print("I am going to exicute an function ")
    func()
    print("the function is exicuted ")
  return new_function

@decorator # here we altering the function say_hi  but the calling part is same .... 
def say_hi():
  print(f"helooooowwwwwwwww")

say_hi()

#h = decorator(say_hi)
#h() # heree we calling an function but it look shaddy because first we asssignig with an varialble which also work as function on calliing it insted of all this we can use the @decorator before the function we are altering 

#here the h() is like :

 def h():
    print("I am going to exicute an function ")
    #func() printing the SAY_HI function 
    print("the function is exicuted ")
'''


# decorator with arrguments 

def  repete(n): # number of time the function should repete 
  def decorator(func): # taking another function 
    def wrapper(a):# making new function with same argyumenrt 
      for i in range(n): # loop for reopetation with the same arr as the def repete 
        func(a) # function passed in decorator 
    return wrapper # return the new function 
  return decorator # return the decorator to the repete function 

@repete(7)
def say_hi(a):
  print(f"helooooowwwwwwwww {a}")

'''
the hellow function is become :
  def decorator(func)
    def wrapper(a):
      for i in range(n):
        func()   here the function 'say_hi(a)'  it printing the thing 
    return wrapper
  return decorator 
'''
say_hi("bhanu")

