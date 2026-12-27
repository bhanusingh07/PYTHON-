# args is used to collect multiple value as we needed it in adddition and it store value in as tuple 
from functools import reduce
def sum(a,b):
  sum = a + b 
  return sum 

print(sum(33,4))# it give an output 
#print(sum(33,4,45))# it throw qan error p[passing more then the patameter ] an output so we use args 

'''def sum2(*args):
 # it gives value in  form of tuples ..
 total = 0
 for item in args:
   total += item 
 return total
print(sum2(4,5,5))

'''

def sum(a,b):
  return a+b
def total(*args):
  return reduce(sum,args)

print(total(2,33,54,34))

def sum12(*args):
 add = reduce(lambda x,y:x+y , args)
 return add 
sum12(3,4,5,6,4,5,4,3,2,)