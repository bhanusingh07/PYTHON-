# PRACTICING PROGRAMS ..... 
'''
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



# prectice questions coveering function lambda function recursion module pip variable scope and docstring 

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


#  prectice of data_structure in python 

fruits = ["apple", "banana", "cherry"] 
print(fruits[0])
fruits[1] = "Oranges"
print(len(fruits))
print(fruits)

number = []
for i in range(1,11):
  number.append(i)
print(number) 

number2 = [i for i in range(1, 12)]
print(number2)

numbers = [5, 2, 9, 1, 7] 
numbers.append(10)

print(numbers)
numbers.sort()
print(numbers)
numbers.remove(2)
print(numbers)

names = ["Alice"," Bob","Charlie"]
#names.insert("David",0) error 
names.insert(1,"David")
#print(names)
print(names)

coordinates = (10, 20)
print(coordinates[0])
print(coordinates[1])

coorlist = list(coordinates)
coorlist[0] = 20
coorlist[1] = 10

coordinates = tuple(coorlist)
print(coordinates)



my_set = {1,2,3,4,3}
print(my_set)# output = 1,2,3,4

my_set.add(5)
print(my_set)
my_set.remove(2)
print(my_set)
print(my_set.__contains__(4))


a = {1, 2, 3}
b = {3, 4, 5}

print(a.union(b))
print(a.intersection(b))
print(a.difference(b))

student = {"name": "John", "age": 20, "grade": "A"}
print(student["name"])

student["grade"] = "A+"
print(student)
student["City"] = "Delhi"

print(student)

friends = {"bhanu":5836,"nanu":485768 ,"jatin": 94837 }
print(friends.keys())
print(friends.values())
for key,value in friends.items():
  print(key ,value)
'''

#BONUS CHALLANGES 
# Write a program that takes a list of numbers and removes all duplicates using a set :
'''
def remove_duplicate(number):
  return list(set(number))

num = [1,2,3,4,5,32,2,2,1,34,5]
removed_dup = remove_duplicate(num)

print("Original list :",num)
print("filltered list :",removed_dup)
'''
# Given a dictionary of products and their prices, find the product with the highest price.

#product = {"Phone": 576 , "charger": 374 , "banana":5783 , "apple": 84357}
'''
def maximum_price_product(product):
  return max(product.items(),key = lambda x:x[1])

product = {"Phone":576 , "charger":374 , "banana":5783 , "apple":84357}

max_product_price , price = maximum_price_product(product)
print(f"the most expensive product is '{max_product_price}' and with '{price}'") 

'''
# Write a program that merges two dictionaries into one.
# method 1
'''
def marging_dist(dist1,dist2):
  return {**dist1 ,**dist2}

d1 = {"A":2,"b":2}
d2 = {"c":2,"d":2}

print(marging_dist(d1,d2))
# method 2 
d1.update(d2)
print(d1)
'''


class Animal:
  def __init__(self,name):
    self.name = name
  def speak(self):
    print({self.name})
class Dog(Animal):
 def speak(self):
   print(self.name)
 def __repr__(self):
   return f"the name of the dog is { self.name}" 

d1 = Dog("Rex")  
d1.speak()
print(repr(d1))