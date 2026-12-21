# PRACTICING PROGRAMS ..... 
import math
import hl_module
#Q1: even or odd 

def even_odd(num):
  if (num%2 ) == 0:
    print("Input is even",num)
  else:
    print("Input is odd", num)
    return num

num = int(input("Enter num to check even or odd : "))
reault = even_odd(num)

#LARGER IN THREE INPUT 
def large(num1,num2,num3):
  if(num1>num2) and (num1>num3):
      print(f"{num1} is the first and  largest value")
  elif (num2>num1)and(num2>num3):
     print(f"{num2} is the second and largrst value")
  else:
      print(f"{num3} is the third and largest value")
 
num1 = int(input("first value ? : "))
num2 = int(input("sec value ? : "))
num3 = int(input("third value ? : "))
result = large(num1,num2,num3)

print("#=========CALCULATOR========#")
value = int(input("Enter first value "))
value_sec = int(input("Enter second value "))
print("CHOSE  OPERATION TO PERFORM \t"
"\n1.ADD"
"\n2.subtract" 
"\n3.division"
"\n4.multiplication")
operation = int(input("Enter operation number : "))

match operation:
   case 1:
      print("ADDITON is :",value+value_sec)
   case 2:
      print("ADDITON is :",value-value_sec)
   case 3:
      print("ADDITON is :",value/value_sec)
   case 4:
      print("ADDITON is :",value*value_sec)

num_table = int(input("Enter number for generate table : "))
for  i in range(1,11):
   print(num_table ,"X ",i,  "=",i*num_table)


# module caling 

import hl_module

n = int(input("enter total number obtained : "))
m = int(input("enter total number of subjects : "))

print(hl_module.cal_percentage(n,m))
print(hl_module.factorial(5))

'''

# prectice questions coveering function lambda function recursion module pip variable scope and docstring 
'''
def greet():
  return f"Helow , python learners ! "

print(greet())

def square(num):
  square_num = num*num
  return f"the square of given number is {square_num}"
print(square(4))

def full_name(first , last ):
  first_name = input("enter your first name ")
  last_name = input("enter your last name ")
  return f"your full name is {first_name} {last_name}"

def callen_area(length,width = 10):
  area = length*width
  return f"{area} is the area of reactungle "

print(callen_area(10))
print(callen_area(20,20))

sum = lambda x,y:x+y
print(sum(5,9))

def sum_of_all(num):
  if num == 0:
     return 0
  else:
   return num%10 + sum_of_all(num//10)
val_asked = int(input("Entere value to get the sum of all digilt : "))
result = sum_of_all(val_asked)
print(f"the sum of all digit of input are : {result} ")


def square_root(num):
 return math.sqrt(num)

num = int(input("Entere valure to find out the square root of it "))
print(square_root(num))
print(math.sin(math.radians(90)))

print(hl_module.is_even(4))

def safe_divide(a,b):
  if b == 0 :
    return "cann not divide by zero"
  else:
    return a/b 
print(safe_divide(4,2))
print(safe_divide(4,0))



def fabonacci_num(n):
  if n == 0 or n == 1 :
   return n  
  else:
   return fabonacci_num(n-2) + fabonacci_num(n-1)
print(fabonacci_num(9))


square  = lambda x:x*x
list1 =  [1, 2, 3, 4, 5]
print(list(map(square,list1)))

