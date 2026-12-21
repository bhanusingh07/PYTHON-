# FUNCTION SCOPE AND LIFETIME IS EXPLAINED AS :

# local : we define an new variable inside a finction 
# global : we define it out side of an function 

x=1 # here the x is act as an global finction where x is not going to change {i wish she also have a global scope in my life}

def cal_sum(a,b):
  sum = a+b
  x=5 # here we have x as local variable it get distroyed after the function is done 
  return sum

print(cal_sum(2,3)) # output = 5
print(x) #output is 1 

