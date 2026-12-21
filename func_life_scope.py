# FUNCTION SCOPE AND LIFETIME IS EXPLAINED AS :

# local : we define an new variable inside a finction 
# global : we define it out side of an function 

x=1  # here the x is act as an global finction where x is not going to change {i wish she also have a global scope in my life}

def cal_sum(a,b):
  sum = a+b
  x=5 # here we have x as local variable it get distroyed after the function is done 
  return sum

print(cal_sum(2,3)) # output = 5
print(x) #output is 1 

def sub(n,m):
   print("you are doing subtraction")
   s = n - m
   global z
   z = 546
   return s 

print(sub(5,2))
print(z)

#writring too much global keyword can create mess so we avoid it MOST OF THE TIME 

#DOCKSTRING __doc__

#socstring is used to describen an function to other write what is the function is going to do and what kind of porameter it takes and return 
# ---> it uses the tripple quotes and we docoment everything aafter defining an function ex--

def bhanu(name):
  '''Here we taking a "name" word as  a parameter and printing a massage whenever this function is called '''
  return f"hellow from {name}"
print(bhanu.__doc__)
print(bhanu("manish"))

# before using the __doc__ the triplw coted thing is not going to appere on the terminal 


